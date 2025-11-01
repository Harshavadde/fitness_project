from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    UserViewSet, UserProfileViewSet, FoodItemViewSet,
    MealViewSet, WorkoutTypeViewSet, WorkoutViewSet,
    DailySummaryViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'profiles', UserProfileViewSet, basename='profile')
router.register(r'foods', FoodItemViewSet, basename='food')
router.register(r'meals', MealViewSet, basename='meal')
router.register(r'workout-types', WorkoutTypeViewSet, basename='workout-type')
router.register(r'workouts', WorkoutViewSet, basename='workout')
router.register(r'summaries', DailySummaryViewSet, basename='summary')

urlpatterns = [
    path('', include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]


