# Deployment Guide

This guide covers deploying the Calorie/Fitness Tracker application to various platforms.

## Prerequisites

- Git/GitHub account
- Python 3.11+ installed
- Node.js 18+ installed
- MySQL database (for production)

## Deployment Options

### Option 1: Heroku

#### Backend Deployment

1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

2. Login to Heroku:
   ```bash
   heroku login
   ```

3. Create a new app:
   ```bash
   cd backend
   heroku create your-app-name
   ```

4. Add MySQL addon:
   ```bash
   heroku addons:create cleardb:ignite
   ```

5. Set environment variables:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

6. Deploy:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

7. Run migrations:
   ```bash
   heroku run python manage.py migrate
   heroku run python manage.py init_data
   ```

#### Frontend Deployment

1. Install Netlify CLI or use Netlify web interface

2. Build the project:
   ```bash
   cd frontend
   npm run build
   ```

3. Deploy to Netlify:
   - Drag and drop the `build` folder to Netlify
   - Or use CLI: `netlify deploy --prod`

4. Set environment variable in Netlify:
   - `REACT_APP_API_URL=https://your-app-name.herokuapp.com/api`

### Option 2: Render

#### Backend Deployment

1. Push code to GitHub

2. Go to https://render.com and connect your repository

3. Create new Web Service:
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - Start Command: `gunicorn calorie_tracker.wsgi:application`

4. Add environment variables:
   - `SECRET_KEY`
   - `DATABASE_URL`
   - `ALLOWED_HOSTS`
   - `DEBUG=False`

5. Deploy

#### Frontend Deployment

1. Create new Static Site on Render

2. Build Command: `npm run build`
   Publish Directory: `build`

3. Add environment variable:
   - `REACT_APP_API_URL=https://your-backend.onrender.com/api`

### Option 3: AWS EC2

#### Setup

1. Launch EC2 instance (Ubuntu 22.04)

2. SSH into instance:
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-ip
   ```

3. Install dependencies:
   ```bash
   sudo apt update
   sudo apt install python3-pip nginx mysql-server git
   ```

4. Clone repository:
   ```bash
   git clone your-repo-url
   cd calorie-tracker
   ```

#### Backend Setup

1. Install Python dependencies:
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt gunicorn
   ```

2. Configure database:
   ```bash
   sudo mysql
   CREATE DATABASE calorie_tracker;
   CREATE USER 'tracker_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON calorie_tracker.* TO 'tracker_user'@'localhost';
   EXIT;
   ```

3. Update settings.py for MySQL

4. Run migrations:
   ```bash
   python manage.py migrate
   python manage.py init_data
   python manage.py createsuperuser
   ```

5. Create systemd service:
   ```bash
   sudo nano /etc/systemd/system/calorie-tracker.service
   ```

   Add:
   ```ini
   [Unit]
   Description=Calorie Tracker Backend
   After=network.target

   [Service]
   User=ubuntu
   WorkingDirectory=/home/ubuntu/calorie-tracker/backend
   Environment="PATH=/home/ubuntu/calorie-tracker/backend/venv/bin"
   ExecStart=/home/ubuntu/calorie-tracker/backend/venv/bin/gunicorn calorie_tracker.wsgi:application --bind 0.0.0.0:8000

   [Install]
   WantedBy=multi-user.target
   ```

6. Start service:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl start calorie-tracker
   sudo systemctl enable calorie-tracker
   ```

7. Configure Nginx:
   ```bash
   sudo nano /etc/nginx/sites-available/calorie-tracker
   ```

   Add:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }

       location /static/ {
           alias /home/ubuntu/calorie-tracker/backend/staticfiles/;
       }
   }
   ```

   Enable site:
   ```bash
   sudo ln -s /etc/nginx/sites-available/calorie-tracker /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

#### Frontend Setup

1. Install Node.js:
   ```bash
   curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
   sudo apt install -y nodejs
   ```

2. Build frontend:
   ```bash
   cd ../frontend
   npm install
   npm run build
   ```

3. Configure Nginx for frontend:
   ```bash
   sudo nano /etc/nginx/sites-available/calorie-tracker-frontend
   ```

   Add:
   ```nginx
   server {
       listen 80 default_server;
       server_name _;

       root /home/ubuntu/calorie-tracker/frontend/build;
       index index.html;

       location / {
           try_files $uri $uri/ /index.html;
       }

       location /api {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

4. Enable and restart:
   ```bash
   sudo ln -s /etc/nginx/sites-available/calorie-tracker-frontend /etc/nginx/sites-enabled/
   sudo systemctl restart nginx
   ```

### Option 4: Docker

1. Ensure Docker and Docker Compose are installed

2. Clone repository and navigate to project root

3. Build and run:
   ```bash
   docker-compose up --build
   ```

4. Access application:
   - Frontend: http://localhost
   - Backend: http://localhost:8000
   - API: http://localhost:8000/api

5. Initialize data:
   ```bash
   docker-compose exec backend python manage.py init_data
   docker-compose exec backend python manage.py createsuperuser
   ```

## Post-Deployment

1. Create admin user:
   ```bash
   python manage.py createsuperuser
   ```

2. Initialize data:
   ```bash
   python manage.py init_data
   ```

3. Verify API endpoints:
   - `GET /api/workout-types/`
   - `GET /api/foods/`

4. Test authentication:
   - Register a new user
   - Login and verify JWT token

## Security Checklist

- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS
- [ ] Use HTTPS
- [ ] Set up database backups
- [ ] Configure CORS properly
- [ ] Use environment variables for secrets
- [ ] Enable Django security middleware
- [ ] Set up monitoring and logging

## Environment Variables

### Backend

- `SECRET_KEY`: Django secret key
- `DEBUG`: True/False
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `DATABASE_URL`: Database connection string
- `CORS_ALLOWED_ORIGINS`: Comma-separated list of allowed origins

### Frontend

- `REACT_APP_API_URL`: Backend API URL

## Monitoring

Consider setting up:
- Error tracking (Sentry)
- Application monitoring (New Relic, DataDog)
- Log aggregation (Papertrail, Loggly)
- Uptime monitoring (UptimeRobot, Pingdom)

## Database Migrations

Always run migrations after deploying:
```bash
python manage.py makemigrations
python manage.py migrate
```

## SSL/HTTPS

Use Certbot with Let's Encrypt:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

## Troubleshooting

1. Check logs:
   - Heroku: `heroku logs --tail`
   - Render: Dashboard logs
   - EC2: `sudo journalctl -u calorie-tracker -f`

2. Verify database connection

3. Check environment variables

4. Ensure ports are open in firewall

5. Verify static files are collected


