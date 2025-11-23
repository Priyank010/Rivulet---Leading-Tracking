# Quick Start Guide - Add Your First Website

## 🚀 Complete Setup in 5 Minutes

### Step 1: Start Your Servers

**Terminal 1 - Backend:**
```bash
cd backend
python manage.py runserver
```
✅ Backend running on `http://localhost:8000`

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
✅ Frontend running on `http://localhost:5173`

---

### Step 2: Login to Dashboard

1. Open browser: `http://localhost:5173`
2. **If you don't have an account:**
   - Click **"Register"**
   - Fill in:
     - Email: `your@email.com`
     - Username: `yourusername`
     - Password: `yourpassword`
     - Confirm Password: `yourpassword`
   - Click **"Register"**
   - You'll be automatically logged in

3. **If you have an account:**
   - Click **"Login"**
   - Enter your email and password
   - Click **"Login"**

---

### Step 3: Add Your First Website

1. **Click "Websites"** in the navigation menu (top bar)

2. **Click "Add Website"** button (top right)

3. **Fill in the form:**
   - **Website URL**: Enter any URL (even `http://localhost` works for testing)
     - Examples:
       - `https://example.com`
       - `http://localhost`
       - `https://yourwebsite.com`
   - **Website Name** (Optional): Give it a name like "My Test Website"

4. **Click "Add Website"**

✅ **A token is automatically generated!** You'll see it on the website card.

---

### Step 4: Copy Your Token

After adding the website, you'll see a card showing:
- Website name/URL
- **Token**: `9ufGUPtvC5Onz0Dvyg4F1SKu` ← **Copy this!**
- Form count: 0

**Copy the token** - you'll need it for the embed script.

---

### Step 5: Get Embed Code (Optional - for specific forms)

**Option A: Get embed code for a specific form**
1. Click **"Manage Forms"** on your website card
2. Click **"Get Embed Code"** on any form
3. Copy the script tag

**Option B: Use token directly (Recommended)**
You can use the token directly in your HTML:
```html
<script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
```

---

### Step 6: Add Script to Your Website

1. **Open your HTML file** (or website template)

2. **Add the script in the `<head>` section:**
```html
<head>
    <!-- Your other head content -->
    <script src="http://localhost:8000/embed.js?token=9ufGUPtvC5Onz0Dvyg4F1SKu"></script>
</head>
```

3. **Replace `9ufGUPtvC5Onz0Dvyg4F1SKu`** with your actual token

4. **Save the file**

---

### Step 7: Test It!

1. **Open your HTML file in a browser**

2. **Open Developer Tools** (F12) → Console tab

3. **You should see:**
   - `Rivulet: Script loaded with token: ...`
   - `Rivulet: Found X form(s) on this page`
   - `Rivulet: Tracking initialized for X form(s)`

4. **Fill out and submit a form**

5. **Check console** - should see:
   - `Rivulet: Form submission detected`
   - `Rivulet: Lead captured successfully!`

6. **Check your dashboard:**
   - Go to **"Leads"** page
   - You should see the submitted form data!

---

## 📝 Important Notes

### Forms Are Optional!
- **You don't need to register forms first!**
- The system will automatically create a form when it receives the first submission
- Just add the script tag and it will work

### Token is Website-Specific
- Each website has its own unique token
- Use the correct token for each website
- Token is shown on the website card in the dashboard

### Script Works on All Forms
- Once added, the script automatically tracks ALL forms on the page
- No need to configure each form separately

---

## 🎯 Quick Test Checklist

- [ ] Backend server running (`python manage.py runserver`)
- [ ] Frontend server running (`npm run dev`)
- [ ] Logged into dashboard
- [ ] Website added (token generated)
- [ ] Token copied
- [ ] Script tag added to HTML file
- [ ] Test form opened in browser
- [ ] Console shows "Tracking initialized"
- [ ] Form submitted
- [ ] Lead appears in dashboard

---

## 🆘 Troubleshooting

### "I can't add a website"
- Make sure you're logged in
- Check backend server is running
- Check browser console for errors

### "Token is not showing"
- Refresh the page
- Make sure website was created successfully
- Check if migrations are run: `python manage.py migrate`

### "Script not working"
- Check token is correct (exact match, case-sensitive)
- Check backend server is running
- Open browser console for error messages
- Check Network tab to see if request is being made

---

## ✅ You're Done!

Once you've added the script to your website, it will automatically:
- ✅ Detect all forms on the page
- ✅ Capture form submissions
- ✅ Save leads to your database
- ✅ Show them in your dashboard

No additional configuration needed!

