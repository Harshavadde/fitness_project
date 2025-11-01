from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import (
    UserProfile, FoodItem, Meal, MealItem, 
    WorkoutType, Workout, DailySummary
)


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom JWT token serializer with additional user info"""
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        return token


class UserSerializer(serializers.ModelSerializer):
    """User registration serializer"""
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password', 'first_name', 'last_name')
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    """User profile serializer"""
    class Meta:
        model = UserProfile
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class FoodItemSerializer(serializers.ModelSerializer):
    """Food item serializer"""
    class Meta:
        model = FoodItem
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class MealItemSerializer(serializers.ModelSerializer):
    """Meal item serializer with calculated macros"""
    food_item = FoodItemSerializer(read_only=True)
    food_item_id = serializers.IntegerField(write_only=True)
    calories = serializers.ReadOnlyField()
    protein = serializers.ReadOnlyField()
    carbs = serializers.ReadOnlyField()
    fats = serializers.ReadOnlyField()

    class Meta:
        model = MealItem
        fields = '__all__'


class MealSerializer(serializers.ModelSerializer):
    """Meal serializer with items"""
    items = MealItemSerializer(many=True, read_only=True)
    total_calories = serializers.SerializerMethodField()
    total_protein = serializers.SerializerMethodField()
    total_carbs = serializers.SerializerMethodField()
    total_fats = serializers.SerializerMethodField()

    class Meta:
        model = Meal
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

    def get_total_calories(self, obj):
        return sum(item.calories for item in obj.items.all())

    def get_total_protein(self, obj):
        return sum(item.protein for item in obj.items.all())

    def get_total_carbs(self, obj):
        return sum(item.carbs for item in obj.items.all())

    def get_total_fats(self, obj):
        return sum(item.fats for item in obj.items.all())


class WorkoutTypeSerializer(serializers.ModelSerializer):
    """Workout type serializer"""
    class Meta:
        model = WorkoutType
        fields = '__all__'


class WorkoutSerializer(serializers.ModelSerializer):
    """Workout session serializer"""
    workout_type = WorkoutTypeSerializer(read_only=True)
    workout_type_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Workout
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class DailySummarySerializer(serializers.ModelSerializer):
    """Daily summary serializer"""
    class Meta:
        model = DailySummary
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


