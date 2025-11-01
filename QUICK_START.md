# Quick Start Guide

Get the Calorie Tracker up and running in 5 minutes!

## Prerequisites

- Python 3.11+ installed
- Node.js 18+ installed
- Git installed

## Step-by-Step Setup

### 1. Backend Setup (Terminal 1)

```bash
# Navigate to backend
cd backend

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate

# Install dependencies (already done, but if needed)
pip install -r requirements.txt

# Make sure database is ready
python manage.py migrate

# Initialize sample data
python manage.py init_data

# Start server
python manage.py runserver
```

Backend will run at: http://localhost:8000

### 2. Frontend Setup (Terminal 2)

```bash
# Navigate to frontend
cd frontend

# Install dependencies (already done)
npm install

# Start development server
npm start
```

Frontend will run at: http://localhost:3000

### 3. Test the Application

1. Open http://localhost:3000 in your browser
2. Click "Register" to create an account
3. Fill in username, email, and password
4. Click "Login" and enter credentials
5. You're in! Explore:
   - Update profile settings
   - Add a meal
   - Log a workout
   - View dashboard analytics

## Sample Workflow

### Adding Your First Meal

1. Click "Meals" in navigation
2. Click "Add Meal" button
3. Select meal type (Breakfast, Lunch, Dinner, Snack)
4. Search for a food (e.g., "apple")
5. Select the food from results
6. Enter quantity in grams (e.g., 100)
7. Click "Add Item"
8. Repeat for more items
9. Click "Create Meal"

### Logging Your First Workout

1. Click "Workouts" in navigation
2. Click "Add Workout" button
3. Select workout type (Running, Cycling, etc.)
4. Enter duration in minutes (e.g., 30)
5. Calories will auto-calculate, or enter manually
6. Click "Add Workout"

### Viewing Your Progress

1. Click "Dashboard"
2. See today's progress
3. View weekly analysis
4. Track calorie goals

## Troubleshooting

### Backend won't start

- Check if port 8000 is in use
- Verify Python version: `python --version`
- Try: `python manage.py migrate` again

### Frontend won't start

- Check if port 3000 is in use
- Verify Node version: `node --version`
- Delete `node_modules` and run `npm install`

### API connection errors

- Ensure backend is running on port 8000
- Check browser console for errors
- Verify CORS settings in backend

### Can't search foods

- Run `python manage.py init_data` again
- Check backend terminal for errors

## Next Steps

- Deploy to production (see deployment.md)
- Customize for your needs
- Add more food items
- Create custom workout types

## Common Commands

```bash
# Backend
python manage.py runserver          # Start dev server
python manage.py migrate            # Run migrations
python manage.py createsuperuser    # Create admin user
python manage.py init_data          # Add sample data

# Frontend
npm start                           # Start dev server
npm run build                       # Build for production
npm test                            # Run tests
```

## Getting Help

- Check README.md for detailed docs
- Review deployment.md for deployment info
- Check browser console for errors
- Review Django logs in terminal

Happy tracking! 🏃‍♂️💪


