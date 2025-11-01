# Testing Guide

## Backend API Testing

### Using Django Admin

1. Create superuser:
   ```bash
   cd backend
   python manage.py createsuperuser
   ```

2. Start server:
   ```bash
   python manage.py runserver
   ```

3. Access admin: http://localhost:8000/admin

4. View and manage:
   - Users
   - Food Items
   - Meals
   - Workouts
   - Daily Summaries

### Using curl or Postman

#### Register User
```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"testpass123"}'
```

#### Login
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

Save the `access` token for subsequent requests.

#### Get Today's Meals
```bash
curl -X GET http://localhost:8000/api/meals/today/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Search Foods
```bash
curl -X GET "http://localhost:8000/api/foods/search/?q=apple" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Create Meal
```bash
curl -X POST http://localhost:8000/api/meals/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "meal_type": "breakfast",
    "consumed_at": "2025-01-01T08:00:00Z",
    "items": [
      {
        "food_item_id": 1,
        "quantity_grams": 100
      }
    ]
  }'
```

#### Get Dashboard Stats
```bash
curl -X GET http://localhost:8000/api/summaries/dashboard_stats/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get Weekly Analysis
```bash
curl -X GET http://localhost:8000/api/summaries/weekly_analysis/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Create Workout
```bash
curl -X POST http://localhost:8000/api/workouts/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "workout_type_id": 1,
    "duration_minutes": 30,
    "calories_burned": 300,
    "performed_at": "2025-01-01T18:00:00Z"
  }'
```

## Frontend Testing

### Manual Testing Checklist

#### Authentication Flow
- [ ] Register new user with valid data
- [ ] Register with duplicate username (should fail)
- [ ] Register with weak password (should fail)
- [ ] Login with valid credentials
- [ ] Login with invalid credentials (should show error)
- [ ] Logout and verify redirect to login
- [ ] Protected routes redirect to login when not authenticated

#### Dashboard
- [ ] View today's calorie progress
- [ ] See weekly statistics
- [ ] View trend indicators
- [ ] Progress bar displays correctly
- [ ] Refresh page maintains authentication

#### Meals
- [ ] Search for foods
- [ ] Add multiple items to a meal
- [ ] Remove items from meal before creating
- [ ] Create meal with items
- [ ] View today's meals
- [ ] See meal totals (calories, macros)
- [ ] Delete meal items

#### Workouts
- [ ] View workout types
- [ ] Create a workout
- [ ] View today's workouts
- [ ] Edit workout duration
- [ ] Calculate calories burned

#### Profile
- [ ] Update calorie goal
- [ ] Change activity level
- [ ] Update height and weight
- [ ] Save and verify changes persist

#### Error Handling
- [ ] Invalid API response shows error message
- [ ] Network errors are handled gracefully
- [ ] Loading states display during requests
- [ ] Form validation works correctly

### Browser Console Testing

1. Open browser DevTools (F12)
2. Check Console for errors
3. Monitor Network tab for API calls
4. Verify requests include Authorization header
5. Check responses for correct status codes

### Responsive Testing

Test on different screen sizes:
- Mobile (375px - 767px)
- Tablet (768px - 1023px)
- Desktop (1024px+)

Verify:
- Navigation menu adapts
- Cards stack properly on mobile
- Tables scroll horizontally if needed
- Forms are usable on small screens

## Integration Testing

### Full User Flow Test

1. **User Registration**
   - Register → Auto profile creation

2. **Profile Setup**
   - Set calorie goal → Dashboard updates

3. **Meal Tracking**
   - Add meal → Dashboard reflects changes
   - Search food → Results appear
   - Add multiple items → Totals calculate

4. **Workout Logging**
   - Log workout → Dashboard updates
   - View today's workouts → List displays

5. **Analytics**
   - View weekly analysis → Data appears
   - Check trends → Indicators work

6. **Persistence**
   - Refresh page → Data persists
   - Logout/login → Data loads

## Performance Testing

### Backend
- API response times < 200ms
- Database queries optimized
- Pagination works correctly
- Large datasets handled properly

### Frontend
- Page load < 3 seconds
- React renders smoothly
- No memory leaks
- Efficient re-renders

## Security Testing

### Authentication
- JWT tokens expire correctly
- Refresh tokens work
- Invalid tokens are rejected
- CORS headers are correct

### Authorization
- Users can only access their data
- Profile updates require authentication
- API endpoints are protected

## Data Integrity Testing

### Database
- Foreign keys enforced
- Data validation works
- Constraints prevent invalid data
- Calculations are accurate

### Calculations
- Calorie totals are correct
- Macronutrient values accurate
- Net calories calculate properly
- Weekly averages are correct

## Common Issues & Solutions

### Issue: CORS errors
**Solution**: Verify CORS_ALLOWED_ORIGINS in settings.py includes http://localhost:3000

### Issue: 401 Unauthorized
**Solution**: Check token is included in Authorization header with "Bearer" prefix

### Issue: 404 Not Found
**Solution**: Verify API endpoint URLs match backend urls.py

### Issue: Empty food search results
**Solution**: Run `python manage.py init_data` to populate database

### Issue: Can't login after registration
**Solution**: Check password meets requirements (min 8 chars)

### Issue: Dashboard shows no data
**Solution**: Ensure meals/workouts have been created for today

## Automated Testing (Optional)

Create test files:

### Backend Tests
`backend/api/tests.py`

### Frontend Tests
Update `frontend/src/App.test.js`

Run tests:
```bash
# Backend
python manage.py test

# Frontend
npm test
```

## Load Testing (Production)

Use tools like:
- Apache JMeter
- Locust
- K6

Test:
- Concurrent user sessions
- API endpoint performance
- Database query times
- Memory usage

## Monitoring (Production)

Set up:
- Error logging (Sentry)
- Performance monitoring
- Uptime checks
- Database health
- API usage metrics


