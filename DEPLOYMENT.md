# Deployment Guide for Fur GroomMed

This document provides step-by-step instructions for deploying Fur GroomMed to production.

## Pre-Deployment Checklist

### 1. Environment Variables
Create a `.env` file in production with the following variables:

```bash
# Django Configuration
SECRET_KEY=<generate-a-strong-random-key>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database (PostgreSQL)
DATABASE_URL=postgresql://username:password@localhost:5432/fur_groomed

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
DEFAULT_FROM_EMAIL=noreply@furgroomed.com

# Security Settings (HTTPS Required)
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
SECURE_HSTS_SECONDS=31536000

# Timezone
TIME_ZONE=America/New_York
```

### 2. Generate SECRET_KEY
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 3. Database Setup
```bash
# Create PostgreSQL database
createdb fur_groomed

# Or using psql
psql -U postgres
CREATE DATABASE fur_groomed;
CREATE USER furgroomed_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE fur_groomed TO furgroomed_user;
\q
```

## Deployment Options

### Option 1: Traditional Server (Ubuntu/Debian)

#### 1. Install System Dependencies
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip postgresql nginx
```

#### 2. Clone Repository
```bash
cd /var/www/
sudo git clone https://github.com/yourusername/fur_groomed.git
sudo chown -R $USER:$USER fur_groomed
cd fur_groomed
```

#### 3. Set Up Virtual Environment
```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 4. Configure Environment
```bash
cp .env.example .env
# Edit .env with production values
nano .env
```

#### 5. Run Migrations
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

#### 6. Set Up Gunicorn
```bash
# Test gunicorn
gunicorn --bind 0.0.0.0:8000 fur_groomed.wsgi:application

# Create systemd service
sudo nano /etc/systemd/system/furgroomed.service
```

**furgroomed.service:**
```ini
[Unit]
Description=Fur GroomMed Gunicorn Daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/fur_groomed
Environment="PATH=/var/www/fur_groomed/venv/bin"
ExecStart=/var/www/fur_groomed/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/var/www/fur_groomed/furgroomed.sock \
          fur_groomed.wsgi:application

[Install]
WantedBy=multi-user.target
```

#### 7. Configure Nginx
```bash
sudo nano /etc/nginx/sites-available/furgroomed
```

**furgroomed nginx config:**
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /var/www/fur_groomed/staticfiles/;
    }
    
    location /media/ {
        alias /var/www/fur_groomed/media/;
    }

    location / {
        proxy_pass http://unix:/var/www/fur_groomed/furgroomed.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

#### 8. Enable Site and Start Services
```bash
sudo ln -s /etc/nginx/sites-available/furgroomed /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl start furgroomed
sudo systemctl enable furgroomed
sudo systemctl restart nginx
```

#### 9. Set Up SSL with Let's Encrypt
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### Option 2: Docker Deployment

#### 1. Install Docker and Docker Compose
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker
```

#### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with production values
```

#### 3. Build and Deploy
```bash
docker-compose -f docker-compose.prod.yml up -d --build
docker-compose -f docker-compose.prod.yml exec web python manage.py migrate
docker-compose -f docker-compose.prod.yml exec web python manage.py createsuperuser
docker-compose -f docker-compose.prod.yml exec web python manage.py collectstatic --noinput
```

### Option 3: Platform as a Service

#### Render.com
1. Connect GitHub repository
2. Create Web Service
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn fur_groomed.wsgi:application`
5. Add environment variables from `.env.example`
6. Add PostgreSQL database
7. Deploy

#### PythonAnywhere
1. Upload code via Git or manual upload
2. Create virtual environment
3. Configure WSGI file
4. Set environment variables
5. Run migrations
6. Collect static files

## Post-Deployment

### 1. Test the Application
- Visit your domain
- Test user registration
- Test booking creation
- Test admin panel

### 2. Set Up Monitoring
- Configure logging
- Set up error tracking (Sentry)
- Monitor server resources

### 3. Regular Maintenance
```bash
# Update code
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart furgroomed

# Database backup
pg_dump fur_groomed > backup_$(date +%Y%m%d).sql
```

### 4. Set Up Automated Backups
```bash
# Add to crontab
0 2 * * * pg_dump fur_groomed > /backups/fur_groomed_$(date +\%Y\%m\%d).sql
```

## Troubleshooting

### Check Logs
```bash
# Gunicorn logs
sudo journalctl -u furgroomed -f

# Nginx logs
sudo tail -f /var/log/nginx/error.log

# Django logs
tail -f /var/www/fur_groomed/logs/django.log
```

### Common Issues

**Static files not loading:**
```bash
python manage.py collectstatic --noinput
sudo chown -R www-data:www-data staticfiles/
```

**Database connection error:**
- Check DATABASE_URL in .env
- Verify PostgreSQL is running
- Check database user permissions

**Email not sending:**
- Verify EMAIL_* settings in .env
- Check firewall allows outbound connections on port 587
- Test with console backend first

## Security Recommendations

1. Keep dependencies updated: `pip install -U -r requirements.txt`
2. Regular security audits: `pip install safety && safety check`
3. Monitor access logs
4. Set up fail2ban for SSH protection
5. Enable firewall: `sudo ufw enable`
6. Regular database backups
7. Monitor for Django security updates
8. Use strong passwords for all accounts
9. Implement rate limiting for public endpoints
10. Regular security scanning

## Support

For issues and questions:
- GitHub Issues: [Repository URL]
- Documentation: [Docs URL]
- Email: support@furgroomed.com
