from django.contrib import admin
from .models import (
    UserProfile, FoodItem, Meal, MealItem,
    WorkoutType, Workout, DailySummary
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'daily_calorie_goal', 'activity_level', 'weight_kg', 'height_cm')
    list_filter = ('activity_level',)
    search_fields = ('user__username', 'user__email')


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'calories_per_100g', 'protein_per_100g', 'is_custom', 'created_by')
    list_filter = ('is_custom',)
    search_fields = ('name', 'brand')
    readonly_fields = ('created_at', 'updated_at')


class MealItemInline(admin.TabularInline):
    model = MealItem
    extra = 1


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('user', 'meal_type', 'consumed_at')
    list_filter = ('meal_type', 'consumed_at')
    search_fields = ('user__username',)
    inlines = [MealItemInline]
    readonly_fields = ('created_at', 'updated_at')


@admin.register(WorkoutType)
class WorkoutTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'calories_per_hour')
    search_fields = ('name',)


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ('user', 'workout_type', 'duration_minutes', 'calories_burned', 'performed_at')
    list_filter = ('workout_type', 'performed_at')
    search_fields = ('user__username',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(DailySummary)
class DailySummaryAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'net_calories', 'total_protein', 'goal_met')
    list_filter = ('goal_met', 'date')
    search_fields = ('user__username',)
    readonly_fields = ('created_at', 'updated_at')
