# How to Get Your Token - Step by Step

## 🎯 Quick Steps to Get Your Token

### Step 1: Start Your Backend Server

```bash
cd backend
python manage.py runserver
```

Your backend should be running on `http://localhost:8000`

---

### Step 2: Start Your Frontend (if not already running)

```bash
cd frontend
npm run dev
```

Your frontend should be running on `http://localhost:5173`

---

### Step 3: Login to Dashboard

1. Open browser: `http://localhost:5173`
2. Login with your admin account
   - If you don't have an account, click "Register" first

---

### Step 4: Add a Website

1. Click **"Websites"** in the navigation
2. Click **"Add Website"** button
3. Fill in:
   - **Website URL**: `http://localhost` (or any URL for testing)
   - **Website Name**: `Test Website` (optional)
4. Click **"Add Website"**

✅ **A token will be automatically generated!**

---

### Step 5: Copy Your Token

After adding the website, you'll see:
- Website name/URL
- **Token**: `abcd1234xyz...` (this is what you need!)
- Form count

**Copy the token** - you'll need it for the test form.

---

### Step 6: Use Token in Test Form

1. Open `test-form.html`
2. Find this line:
   ```html
   <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   ```
3. Replace `YOUR_TOKEN` with the token you copied
4. Save the file

---

### Step 7: Test!

1. Open `test-form.html` in your browser
2. Open Developer Tools (F12) → Console
3. Fill out the form
4. Submit
5. Check console for success message
6. Check your Leads dashboard!

---

## 🔍 Where to Find Token in Dashboard

### Option 1: Websites List Page
- Go to **Websites** page
- Each website card shows the token

### Option 2: Website Details
- Click on a website
- Token is displayed in the website information

---

## ⚠️ Troubleshooting

### "I don't see a token"
- Make sure you've added a website
- Refresh the page
- Check if migrations are run (token field might not exist yet)

### "Token is null/empty"
- The token is auto-generated when you create a website
- If it's empty, try:
  1. Delete and recreate the website
  2. Or run: `python manage.py makemigrations` and `python manage.py migrate`

### "Can't add website"
- Make sure you're logged in
- Check backend server is running
- Check browser console for errors

---

## 📝 Quick Test Checklist

- [ ] Backend server running (`python manage.py runserver`)
- [ ] Frontend running (`npm run dev`)
- [ ] Logged into dashboard
- [ ] Website added (token generated)
- [ ] Token copied from dashboard
- [ ] Token pasted in `test-form.html`
- [ ] Test form opened in browser
- [ ] Console shows "Tracking initialized"
- [ ] Form submitted successfully
- [ ] Lead appears in dashboard

---

## 🚀 Alternative: Get Token via API

If you want to get the token programmatically:

```bash
# First, get your auth token (login)
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"your@email.com","password":"yourpassword"}'

# Then get websites (use the access token from above)
curl -X GET http://localhost:8000/api/websites/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# The response will show the token for each website
```

---

## 💡 Pro Tip

You can also get the token from the Forms page:
1. Go to **Websites** → Click **"Manage Forms"** on your website
2. Click **"Get Embed Code"** on any form
3. The snippet will contain the token in the URL

Example snippet:
```html
<script src="http://localhost:8000/embed.js?token=abcd1234xyz"></script>
                                                          ^^^^^^^^^^^^^^^^
                                                          This is your token!
```

