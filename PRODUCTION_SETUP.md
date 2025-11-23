# Production Deployment Checklist

## 🔧 Backend Configuration for Production

### 1. Update settings.py

```python
# backend/rivulet/settings.py

# Security
DEBUG = False
SECRET_KEY = 'your-production-secret-key-here'  # Generate a new one!
ALLOWED_HOSTS = [
    'your-backend-domain.com',
    'your-backend.herokuapp.com',
    # Add all your backend domains
]

# CORS - Only allow your website domains
CORS_ALLOWED_ORIGINS = [
    "https://your-live-website.com",
    "https://www.your-live-website.com",
    # Add all domains where you'll embed the script
]

# Remove this in production:
# CORS_ALLOW_ALL_ORIGINS = True  # ❌ Don't use in production!
```

### 2. Environment Variables (Recommended)

Create `.env` file:
```env
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=your-database-url
```

Update `settings.py` to use environment variables:
```python
import os
from dotenv import load_dotenv

load_dotenv()

DEBUG = os.getenv('DEBUG', 'False') == 'True'
SECRET_KEY = os.getenv('SECRET_KEY', 'fallback-key')
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')
```

---

## 📦 Quick Deployment Options

### Option 1: Heroku (Easiest)

```bash
# Install Heroku CLI first: https://devcenter.heroku.com/articles/heroku-cli

cd backend

# Login
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set DEBUG=False
heroku config:set SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')

# Deploy
git init
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser (optional)
heroku run python manage.py createsuperuser
```

**Your backend URL will be:** `https://your-app-name.herokuapp.com`

---

### Option 2: Railway

1. Go to https://railway.app
2. Sign up/login
3. Click "New Project"
4. Select "Deploy from GitHub" or "Empty Project"
5. Add your backend code
6. Set environment variables
7. Deploy!

---

### Option 3: PythonAnywhere

1. Sign up at https://www.pythonanywhere.com
2. Upload your code
3. Configure web app
4. Set up database
5. Run migrations

---

## 🌐 Update Your Live Website

### Get Your Production Embed Code

1. **Login to your production dashboard**
   - URL: `https://your-backend.herokuapp.com` (or your domain)

2. **Go to Websites → Your Website**

3. **Copy the embed code:**
```html
<script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
```

4. **Add to your live website** (see platform-specific instructions above)

---

## ✅ Testing Checklist

### Before Going Live:
- [ ] Backend deployed and accessible
- [ ] Can access dashboard at production URL
- [ ] CORS configured for your domain
- [ ] HTTPS enabled
- [ ] Test script loads on staging page
- [ ] Test form submission works
- [ ] Lead appears in dashboard

### After Going Live:
- [ ] Monitor for errors
- [ ] Check leads are being captured
- [ ] Verify analytics are working
- [ ] Set up backups (if needed)

---

## 🔍 Verify It's Working

### Test Script Loading:
```bash
# In browser console on your live site:
# Should see: "Rivulet: Script loaded with token: ..."
```

### Test API Endpoint:
```bash
curl -X POST https://your-backend.herokuapp.com/api/leads/submit/YOUR_TOKEN/ \
  -H "Content-Type: application/json" \
  -d '{"test":"data"}'
```

### Check Dashboard:
- Login to production dashboard
- Go to Leads page
- Should see test submissions

---

## 🎯 Quick Reference

**Development:**
- Backend: `http://localhost:8000`
- Script: `http://localhost:8000/embed.js?token=...`

**Production:**
- Backend: `https://your-backend.herokuapp.com`
- Script: `https://your-backend.herokuapp.com/embed.js?token=...`

**Only change:** The backend URL in the script tag!

