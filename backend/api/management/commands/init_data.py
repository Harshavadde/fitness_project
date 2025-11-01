from django.core.management.base import BaseCommand
from api.models import WorkoutType, FoodItem


class Command(BaseCommand):
    help = 'Initialize workout types and common food items'

    def handle(self, *args, **options):
        # Create workout types
        workout_types = [
            {'name': 'Running', 'calories_per_hour': 600, 'description': 'Moderate pace running'},
            {'name': 'Cycling', 'calories_per_hour': 500, 'description': 'Moderate pace cycling'},
            {'name': 'Swimming', 'calories_per_hour': 550, 'description': 'Freestyle swimming'},
            {'name': 'Walking', 'calories_per_hour': 250, 'description': 'Brisk walking'},
            {'name': 'Weight Lifting', 'calories_per_hour': 350, 'description': 'Strength training'},
            {'name': 'Yoga', 'calories_per_hour': 200, 'description': 'Hatha yoga'},
            {'name': 'HIIT', 'calories_per_hour': 800, 'description': 'High-intensity interval training'},
            {'name': 'Dancing', 'calories_per_hour': 450, 'description': 'Moderate intensity dancing'},
        ]

        for wt_data in workout_types:
            WorkoutType.objects.get_or_create(
                name=wt_data['name'],
                defaults=wt_data
            )

        self.stdout.write(self.style.SUCCESS('Created workout types'))

        # Create common food items
        common_foods = [
            {'name': 'Apple', 'calories_per_100g': 52, 'protein_per_100g': 0.3, 'carbs_per_100g': 14, 'fats_per_100g': 0.2},
            {'name': 'Banana', 'calories_per_100g': 89, 'protein_per_100g': 1.1, 'carbs_per_100g': 23, 'fats_per_100g': 0.3},
            {'name': 'Chicken Breast', 'calories_per_100g': 165, 'protein_per_100g': 31, 'carbs_per_100g': 0, 'fats_per_100g': 3.6},
            {'name': 'Rice (cooked)', 'calories_per_100g': 130, 'protein_per_100g': 2.7, 'carbs_per_100g': 28, 'fats_per_100g': 0.3},
            {'name': 'Egg', 'calories_per_100g': 155, 'protein_per_100g': 13, 'carbs_per_100g': 1.1, 'fats_per_100g': 11},
            {'name': 'Whole Milk', 'calories_per_100g': 61, 'protein_per_100g': 3.2, 'carbs_per_100g': 4.8, 'fats_per_100g': 3.3},
            {'name': 'Salmon', 'calories_per_100g': 208, 'protein_per_100g': 25, 'carbs_per_100g': 0, 'fats_per_100g': 12},
            {'name': 'Brown Bread', 'calories_per_100g': 247, 'protein_per_100g': 13, 'carbs_per_100g': 41, 'fats_per_100g': 4.2},
            {'name': 'Greek Yogurt', 'calories_per_100g': 59, 'protein_per_100g': 10, 'carbs_per_100g': 3.6, 'fats_per_100g': 0.4},
            {'name': 'Almonds', 'calories_per_100g': 579, 'protein_per_100g': 21, 'carbs_per_100g': 22, 'fats_per_100g': 50},
        ]

        for food_data in common_foods:
            FoodItem.objects.get_or_create(
                name=food_data['name'],
                is_custom=False,
                defaults=food_data
            )

        self.stdout.write(self.style.SUCCESS('Created common food items'))
        self.stdout.write(self.style.SUCCESS('Initialization completed!'))


