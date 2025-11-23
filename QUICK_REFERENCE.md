# Quick Reference Guide

## 🚀 Quick Start (5 Minutes)

### 1. Start Servers
```bash
# Terminal 1 - Backend
cd backend
python manage.py runserver

# Terminal 2 - Frontend
cd frontend
npm run dev
```

### 2. Login
- Open: `http://localhost:5173`
- Register or Login

### 3. Add Website
- Click "Websites" → "Add Website"
- Enter URL and name
- **Copy the token** that's generated

### 4. Register Form (Optional)
- Click "Manage Forms"
- Choose: Auto-detect OR Manual
- For manual: Enter form page URL

### 5. Get Embed Code
- Click "Get Embed Code" on any form
- Copy the script tag

### 6. Add to Website
- Add script to `<head>` of your website
- Test form submission
- Check Leads dashboard

---

## 📋 Step-by-Step Checklist

### Backend Setup
- [ ] `cd backend`
- [ ] `pip install -r requirements.txt`
- [ ] `python manage.py migrate`
- [ ] `python manage.py runserver`

### Frontend Setup
- [ ] `cd frontend`
- [ ] `npm install`
- [ ] `npm run dev`

### Add Website
- [ ] Login to dashboard
- [ ] Go to Websites page
- [ ] Click "Add Website"
- [ ] Enter URL and name
- [ ] Copy generated token

### Register Form
- [ ] Go to Forms page
- [ ] Click "Auto Detect" OR "Add Manually"
- [ ] Review detected fields
- [ ] Form is saved automatically

### Get Embed Code
- [ ] Click "Get Embed Code"
- [ ] Copy script tag
- [ ] Note the token in the URL

### Add to Live Site
- [ ] Add script to `<head>` section
- [ ] Save and publish
- [ ] Test form submission

### Verify
- [ ] Open website in browser
- [ ] Check console: "Rivulet: Tracking initialized"
- [ ] Submit a form
- [ ] Check dashboard → Leads

---

## 🔑 Key URLs

### Development
- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- Embed.js: `http://localhost:8000/embed.js?token=TOKEN`
- API: `http://localhost:8000/api/`

### API Endpoints
- Register: `POST /api/auth/register/`
- Login: `POST /api/auth/login/`
- Websites: `GET/POST /api/websites/`
- Forms: `GET /api/websites/forms/`
- Capture: `POST /api/leads/submit/{token}/`
- Leads: `GET /api/leads/`
- Analytics: `GET /api/leads/analytics/`

---

## 📝 Common Commands

### Backend
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Django shell
python manage.py shell
```

### Frontend
```bash
# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build
```

### Testing
```bash
# Serve test file
npx serve .

# Test API endpoint
curl -X POST http://localhost:8000/api/leads/submit/TOKEN/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com"}'
```

---

## 🎯 Workflow Summary

```
1. Login → Dashboard
2. Add Website → Get Token
3. Register Form → Auto or Manual
4. Get Embed Code → Copy Script
5. Add to Website → In <head>
6. Test → Submit Form
7. View Leads → Dashboard
```

---

## 🔧 Troubleshooting Quick Fixes

| Issue | Quick Fix |
|-------|-----------|
| Script not loading | Check token, verify backend running |
| Form not captured | Check console, verify form has `name` attributes |
| CORS error | Add domain to `CORS_ALLOWED_ORIGINS` |
| Token not found | Verify token matches dashboard exactly |
| No forms detected | Use manual registration instead |

---

## 📱 Platform Quick Links

- **WordPress**: Plugins → Insert Headers and Footers
- **Shopify**: Themes → Edit code → theme.liquid
- **Wix**: Settings → Custom Code
- **Squarespace**: Settings → Code Injection
- **Custom HTML**: Add to `<head>` section

---

For detailed instructions, see [DOCUMENTATION.md](./DOCUMENTATION.md)

