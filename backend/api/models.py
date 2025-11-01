from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class UserProfile(models.Model):
    """Extended user profile with fitness goals and personal info"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], null=True, blank=True)
    height_cm = models.FloatField(validators=[MinValueValidator(0)], null=True, blank=True)
    weight_kg = models.FloatField(validators=[MinValueValidator(0)], null=True, blank=True)
    daily_calorie_goal = models.IntegerField(default=2000, validators=[MinValueValidator(0)])
    activity_level = models.CharField(
        max_length=20,
        choices=[
            ('sedentary', 'Sedentary'),
            ('lightly_active', 'Lightly Active'),
            ('moderately_active', 'Moderately Active'),
            ('very_active', 'Very Active'),
            ('extra_active', 'Extra Active')
        ],
        default='moderately_active'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


class FoodItem(models.Model):
    """Master list of food items with nutritional info"""
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    calories_per_100g = models.FloatField(validators=[MinValueValidator(0)])
    protein_per_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    carbs_per_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    fats_per_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    fiber_per_100g = models.FloatField(default=0, validators=[MinValueValidator(0)])
    is_custom = models.BooleanField(default=False)  # True for user-created items
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='custom_foods', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Meal(models.Model):
    """Record of a meal consumed by a user"""
    MEAL_TYPES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meals')
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    consumed_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-consumed_at']

    def __str__(self):
        return f"{self.meal_type} for {self.user.username} on {self.consumed_at.date()}"


class MealItem(models.Model):
    """Items within a meal with quantity"""
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, related_name='items')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE, related_name='meal_occurrences')
    quantity_grams = models.FloatField(validators=[MinValueValidator(0.1)])
    
    @property
    def calories(self):
        return (self.food_item.calories_per_100g * self.quantity_grams) / 100
    
    @property
    def protein(self):
        return (self.food_item.protein_per_100g * self.quantity_grams) / 100
    
    @property
    def carbs(self):
        return (self.food_item.carbs_per_100g * self.quantity_grams) / 100
    
    @property
    def fats(self):
        return (self.food_item.fats_per_100g * self.quantity_grams) / 100

    def __str__(self):
        return f"{self.food_item.name} ({self.quantity_grams}g)"


class WorkoutType(models.Model):
    """Types of workouts available"""
    name = models.CharField(max_length=100)
    calories_per_hour = models.FloatField(validators=[MinValueValidator(0)])
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Workout(models.Model):
    """Workout session logged by a user"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')
    workout_type = models.ForeignKey(WorkoutType, on_delete=models.CASCADE, related_name='workout_sessions')
    duration_minutes = models.IntegerField(validators=[MinValueValidator(1)])
    calories_burned = models.FloatField(validators=[MinValueValidator(0)])
    performed_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-performed_at']

    def __str__(self):
        return f"{self.workout_type.name} by {self.user.username} on {self.performed_at.date()}"


class DailySummary(models.Model):
    """Daily summary of calories and macros for analytics"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_summaries')
    date = models.DateField()
    total_calories_consumed = models.FloatField(default=0, validators=[MinValueValidator(0)])
    total_calories_burned = models.FloatField(default=0, validators=[MinValueValidator(0)])
    net_calories = models.FloatField(default=0)
    total_protein = models.FloatField(default=0, validators=[MinValueValidator(0)])
    total_carbs = models.FloatField(default=0, validators=[MinValueValidator(0)])
    total_fats = models.FloatField(default=0, validators=[MinValueValidator(0)])
    calories_goal = models.IntegerField(default=2000, validators=[MinValueValidator(0)])
    goal_met = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.username}'s summary for {self.date}"
