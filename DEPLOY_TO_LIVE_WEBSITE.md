# Deploying Rivulet to a Live Website - Complete Guide

## 🎯 Overview

To use Rivulet on a live website, you need to:
1. Deploy your backend to a server (or use your current setup)
2. Update the script URL to point to your production backend
3. Add the script tag to your live website
4. Configure CORS for your domain

---

## 📋 Step-by-Step Guide

### Step 1: Deploy Your Backend (Choose One Option)

#### Option A: Use Your Current Localhost (For Testing Only)
- Keep `http://localhost:8000` (only works if both are on same network)
- ⚠️ **Not recommended for production**

#### Option B: Deploy to a Server (Recommended)

**Popular Options:**
- **Heroku**: Free tier available
- **Railway**: Easy deployment
- **DigitalOcean**: VPS hosting
- **AWS/Google Cloud**: Enterprise solutions
- **PythonAnywhere**: Python-focused hosting

**Quick Heroku Example:**
```bash
# Install Heroku CLI, then:
cd backend
heroku create your-app-name
git init
git add .
git commit -m "Initial commit"
git push heroku main
heroku run python manage.py migrate
```

**After deployment, you'll get a URL like:**
- `https://your-app.herokuapp.com`
- `https://your-app.railway.app`
- etc.

---

### Step 2: Update Backend Settings for Production

Update `backend/rivulet/settings.py`:

```python
# Change these for production:
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'your-backend.herokuapp.com']

# Update CORS to allow your website domain:
CORS_ALLOWED_ORIGINS = [
    "https://your-live-website.com",
    "https://www.your-live-website.com",
    # Add all domains where you'll use the script
]

# Remove this line (only for development):
# CORS_ALLOW_ALL_ORIGINS = True
```

---

### Step 3: Get Your Embed Code

1. **Login to your dashboard** (on your deployed backend)
2. **Go to Websites** → Your website
3. **Click "Get Embed Code"** (or copy the token)
4. **You'll get a script like:**
```html
<script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
```

**Important:** The URL should be your **production backend URL**, not localhost!

---

### Step 4: Add Script to Your Live Website

Choose the method that matches your website platform:

---

## 🌐 Platform-Specific Instructions

### WordPress

#### Method 1: Using a Plugin (Easiest)
1. Install plugin: **"Insert Headers and Footers"** or **"Code Snippets"**
2. Go to plugin settings
3. Paste script in **"Scripts in Header"** section
4. Save

#### Method 2: Edit Theme Files
1. Go to **Appearance → Theme Editor**
2. Select **`header.php`**
3. Find `</head>` tag
4. Add script **before** `</head>`
5. Update file

#### Method 3: Functions.php (Advanced)
Add to `functions.php`:
```php
function add_rivulet_tracking() {
    ?>
    <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
    <?php
}
add_action('wp_head', 'add_rivulet_tracking');
```

---

### Shopify

1. Go to **Online Store → Themes**
2. Click **"..." → Edit code**
3. Open **`theme.liquid`**
4. Find `</head>` tag
5. Add script **before** `</head>`:
```html
<script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
```
6. Save

---

### Wix

1. Go to **Settings → Custom Code**
2. Click **"+ Add Custom Code"**
3. Paste script
4. Set location: **"Head"**
5. Apply to: **"All Pages"** (or specific pages)
6. Save

---

### Squarespace

1. Go to **Settings → Advanced → Code Injection**
2. Paste script in **"Header"** section
3. Save

---

### Custom HTML/Static Site

1. Open your HTML file (or template)
2. Find `<head>` section
3. Add script **before** `</head>`:
```html
<head>
    <!-- Your existing head content -->
    <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
</head>
```

---

### React/Next.js

#### Next.js (App Router)
Create or edit `app/layout.tsx`:
```tsx
export default function RootLayout({ children }) {
  return (
    <html>
      <head>
        <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
      </head>
      <body>{children}</body>
    </html>
  )
}
```

#### Next.js (Pages Router)
Edit `pages/_document.tsx`:
```tsx
import { Html, Head, Main, NextScript } from 'next/document'

export default function Document() {
  return (
    <Html>
      <Head>
        <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
      </Head>
      <body>
        <Main />
        <NextScript />
      </body>
    </Html>
  )
}
```

#### React (Create React App)
Edit `public/index.html`:
```html
<head>
    <!-- Other head content -->
    <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
</head>
```

---

### Vue.js

Edit `index.html`:
```html
<head>
    <!-- Other head content -->
    <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
</head>
```

---

### PHP

Add to your main template or header file:
```php
<head>
    <!-- Other head content -->
    <script src="https://your-backend.herokuapp.com/embed.js?token=YOUR_TOKEN"></script>
</head>
```

---

## ✅ Verification Steps

### Step 1: Check Script is Loading
1. Open your live website
2. Open Developer Tools (F12) → Console
3. Look for: `Rivulet: Script loaded with token: ...`
4. Look for: `Rivulet: Tracking initialized for X form(s)`

### Step 2: Test Form Submission
1. Fill out a form on your live website
2. Submit it
3. Check console for: `Rivulet: Lead captured successfully!`
4. Check your dashboard → Leads page

### Step 3: Verify in Dashboard
1. Login to your Rivulet dashboard
2. Go to **Leads** page
3. You should see the submitted form data

---

## 🔒 Security & Production Checklist

### Backend Security
- [ ] Set `DEBUG = False` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS` properly
- [ ] Use HTTPS (SSL certificate)
- [ ] Set up proper CORS origins (not `*`)
- [ ] Use environment variables for sensitive data

### CORS Configuration
```python
# In settings.py - Only allow your website domains:
CORS_ALLOWED_ORIGINS = [
    "https://your-live-website.com",
    "https://www.your-live-website.com",
]

# Don't use this in production:
# CORS_ALLOW_ALL_ORIGINS = True  # ❌ Remove this!
```

### HTTPS Required
- Your backend must use HTTPS in production
- Update script URL to use `https://` not `http://`
- Most hosting providers provide SSL certificates

---

## 🧪 Testing on Live Site

### Before Going Live
1. **Test on a staging/test page first**
2. **Verify script loads** (check console)
3. **Submit a test form**
4. **Check dashboard** for the lead
5. **Then deploy to production**

### Common Issues

#### CORS Error
**Error:** `Access-Control-Allow-Origin` blocked

**Fix:**
- Add your website domain to `CORS_ALLOWED_ORIGINS` in backend
- Make sure backend URL uses `https://`
- Restart backend server

#### Script Not Loading
**Check:**
- Script URL is correct (production URL, not localhost)
- Token is correct
- Backend server is running
- No ad blockers blocking the script

#### Form Submissions Not Captured
**Check:**
- Browser console for errors
- Network tab - is POST request being made?
- Form fields have `name` attributes
- Backend logs for errors

---

## 📝 Example: Complete Setup

### Backend (Deployed)
- URL: `https://rivulet-api.herokuapp.com`
- CORS configured for: `https://mywebsite.com`

### Frontend Script
```html
<script src="https://rivulet-api.herokuapp.com/embed.js?token=abc123xyz"></script>
```

### Result
- Script loads on `https://mywebsite.com`
- Captures all form submissions
- Sends to `https://rivulet-api.herokuapp.com`
- Leads appear in dashboard

---

## 🚀 Quick Deployment Checklist

- [ ] Backend deployed to server
- [ ] Backend URL is accessible (test in browser)
- [ ] `DEBUG = False` in production
- [ ] `ALLOWED_HOSTS` configured
- [ ] CORS configured for your domain
- [ ] HTTPS enabled on backend
- [ ] Script URL updated to production backend
- [ ] Token copied correctly
- [ ] Script added to live website
- [ ] Tested on staging/test page
- [ ] Verified script loads (console)
- [ ] Tested form submission
- [ ] Verified lead in dashboard

---

## 💡 Pro Tips

1. **Use Environment Variables**
   - Store backend URL and tokens in env vars
   - Easier to switch between dev/prod

2. **Test First**
   - Always test on a staging/test page
   - Verify everything works before production

3. **Monitor Errors**
   - Check "Errors" section in dashboard
   - Monitor backend logs
   - Set up error alerts if possible

4. **Multiple Websites**
   - Each website gets its own token
   - Use the correct token for each website
   - Can track multiple sites from one dashboard

---

## 🆘 Need Help?

If you encounter issues:
1. Check browser console for errors
2. Check backend logs
3. Verify CORS settings
4. Test API endpoint directly with curl
5. Check "Errors" section in dashboard

