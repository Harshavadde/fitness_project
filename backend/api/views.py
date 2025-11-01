from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Sum, Q, F
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from . import models
from .models import (
    UserProfile, FoodItem, Meal, MealItem, 
    WorkoutType, Workout, DailySummary
)
from .serializers import (
    UserSerializer, UserProfileSerializer, FoodItemSerializer,
    MealSerializer, MealItemSerializer, WorkoutTypeSerializer,
    WorkoutSerializer, DailySummarySerializer
)


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for user registration"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Create user profile
        UserProfile.objects.create(user=user)
        
        return Response({
            'user': serializer.data,
            'message': 'User registered successfully'
        }, status=status.HTTP_201_CREATED)


class UserProfileViewSet(viewsets.ModelViewSet):
    """ViewSet for user profiles"""
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get current user's profile"""
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)


class FoodItemViewSet(viewsets.ModelViewSet):
    """ViewSet for food items"""
    serializer_class = FoodItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Return common foods and user's custom foods
        return FoodItem.objects.filter(
            Q(is_custom=False) | Q(created_by=self.request.user)
        )

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user, is_custom=True)

    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search food items by name"""
        query = request.query_params.get('q', '')
        foods = self.get_queryset().filter(name__icontains=query)[:10]
        serializer = self.get_serializer(foods, many=True)
        return Response(serializer.data)


class MealViewSet(viewsets.ModelViewSet):
    """ViewSet for meals"""
    serializer_class = MealSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Meal.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """Create meal with items"""
        items_data = request.data.pop('items', [])
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        meal = serializer.save(user=self.request.user)
        
        # Create meal items
        for item_data in items_data:
            MealItem.objects.create(meal=meal, **item_data)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        """Add item to a meal"""
        meal = self.get_object()
        serializer = MealItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(meal=meal)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['delete'])
    def remove_item(self, request, pk=None):
        """Remove item from a meal"""
        item_id = request.query_params.get('item_id')
        try:
            item = MealItem.objects.get(pk=item_id, meal=self.get_object())
            item.delete()
            return Response({'message': 'Item removed'}, status=status.HTTP_204_NO_CONTENT)
        except MealItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's meals"""
        today = timezone.now().date()
        meals = self.get_queryset().filter(consumed_at__date=today)
        serializer = self.get_serializer(meals, many=True)
        return Response(serializer.data)


class WorkoutTypeViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for workout types (read-only)"""
    queryset = WorkoutType.objects.all()
    serializer_class = WorkoutTypeSerializer
    permission_classes = [IsAuthenticated]


class WorkoutViewSet(viewsets.ModelViewSet):
    """ViewSet for workouts"""
    serializer_class = WorkoutSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's workouts"""
        today = timezone.now().date()
        workouts = self.get_queryset().filter(performed_at__date=today)
        serializer = self.get_serializer(workouts, many=True)
        return Response(serializer.data)


class DailySummaryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for daily summaries with analytics"""
    serializer_class = DailySummarySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DailySummary.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get or create today's summary"""
        today = timezone.now().date()
        summary, created = DailySummary.objects.get_or_create(
            user=request.user,
            date=today,
            defaults={'calories_goal': request.user.profile.daily_calorie_goal}
        )
        
        # Calculate totals from meals and workouts
        meals = Meal.objects.filter(user=request.user, consumed_at__date=today)
        workouts = Workout.objects.filter(user=request.user, performed_at__date=today)
        
        total_calories = sum(
            sum(item.calories for item in meal.items.all())
            for meal in meals
        )
        total_burned = sum(workout.calories_burned for workout in workouts)
        total_protein = sum(
            sum(item.protein for item in meal.items.all())
            for meal in meals
        )
        total_carbs = sum(
            sum(item.carbs for item in meal.items.all())
            for meal in meals
        )
        total_fats = sum(
            sum(item.fats for item in meal.items.all())
            for meal in meals
        )
        
        summary.total_calories_consumed = total_calories
        summary.total_calories_burned = total_burned
        summary.net_calories = total_calories - total_burned
        summary.total_protein = total_protein
        summary.total_carbs = total_carbs
        summary.total_fats = total_fats
        summary.goal_met = summary.net_calories <= summary.calories_goal
        summary.save()
        
        serializer = self.get_serializer(summary)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def weekly_analysis(self, request):
        """Get weekly trend analysis using Pandas"""
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=7)
        
        summaries = self.get_queryset().filter(
            date__gte=start_date,
            date__lte=end_date
        ).order_by('date')
        
        if not summaries.exists():
            return Response({
                'message': 'No data available for the past week'
            })
        
        # Convert to DataFrame
        df = pd.DataFrame(list(summaries.values(
            'date', 'total_calories_consumed', 'total_calories_burned',
            'net_calories', 'total_protein', 'total_carbs', 'total_fats', 'calories_goal'
        )))
        
        # Calculate statistics
        analysis = {
            'avg_daily_calories': float(df['net_calories'].mean()),
            'avg_daily_protein': float(df['total_protein'].mean()),
            'avg_daily_carbs': float(df['total_carbs'].mean()),
            'avg_daily_fats': float(df['total_fats'].mean()),
            'goal_met_days': int((df['net_calories'] <= df['calories_goal']).sum()),
            'total_calories_consumed': float(df['total_calories_consumed'].sum()),
            'total_calories_burned': float(df['total_calories_burned'].sum()),
            'net_calories': float(df['net_calories'].sum()),
            'trends': {
                'calories': {
                    'increasing': float(df['net_calories'].iloc[-1]) > float(df['net_calories'].iloc[0]),
                    'change': float(df['net_calories'].iloc[-1] - df['net_calories'].iloc[0])
                },
                'protein': {
                    'increasing': float(df['total_protein'].iloc[-1]) > float(df['total_protein'].iloc[0]),
                    'change': float(df['total_protein'].iloc[-1] - df['total_protein'].iloc[0])
                }
            }
        }
        
        return Response(analysis)

    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        """Get comprehensive dashboard statistics"""
        today = timezone.now().date()
        
        # Today's stats
        summary, _ = DailySummary.objects.get_or_create(
            user=request.user,
            date=today,
            defaults={'calories_goal': request.user.profile.daily_calorie_goal}
        )
        
        # Calculate today's totals
        meals = Meal.objects.filter(user=request.user, consumed_at__date=today)
        workouts = Workout.objects.filter(user=request.user, performed_at__date=today)
        
        total_calories = sum(
            sum(item.calories for item in meal.items.all())
            for meal in meals
        )
        total_burned = sum(workout.calories_burned for workout in workouts)
        
        # Weekly averages
        start_date = today - timedelta(days=7)
        weekly_summaries = DailySummary.objects.filter(
            user=request.user,
            date__gte=start_date
        )
        
        stats = {
            'today': {
                'calories_consumed': total_calories,
                'calories_burned': total_burned,
                'net_calories': total_calories - total_burned,
                'goal': request.user.profile.daily_calorie_goal,
                'goal_remaining': max(0, request.user.profile.daily_calorie_goal - (total_calories - total_burned)),
                'goal_met': (total_calories - total_burned) <= request.user.profile.daily_calorie_goal
            },
            'this_week': {
                'avg_calories': float(weekly_summaries.aggregate(
                    avg=Sum('net_calories')
                )['avg'] or 0) / 7,
                'goal_met_days': weekly_summaries.filter(
                    net_calories__lte=F('calories_goal')
                ).count()
            }
        }
        
        return Response(stats)
