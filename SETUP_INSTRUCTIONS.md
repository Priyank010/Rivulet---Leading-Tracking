# Complete Setup Instructions for Lead Tracking

## Step-by-Step Guide to Set Up Form Tracking

### Prerequisites
1. ✅ Admin account created and logged in
2. ✅ Website added to the system
3. ✅ At least one form registered (auto-detected or manual)

---

## 📋 Complete Setup Process

### Step 1: Get Your Embed Code

1. **Navigate to Forms Page**
   - Go to **Websites** → Click **"Manage Forms"** on your website
   - Or go directly to: `/websites/{website_id}/forms`

2. **Get Embed Script**
   - Find the form you want to track
   - Click **"Get Embed Code"** button
   - You'll see a snippet like:
   ```html
   <script src="http://your-domain.com/embed.js?token=YOUR_TOKEN"></script>
   ```

3. **Copy the Script Tag**
   - Copy the entire script tag
   - Example: `<script src="http://localhost:8000/embed.js?token=abcd1234xyz"></script>`

---

### Step 2: Add Script to Your Website

#### Option A: Add to HTML `<head>` (Recommended)

1. **Open your website's HTML file** (or your CMS/template editor)
2. **Find the `<head>` section**
3. **Paste the script tag** before the closing `</head>` tag:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
    <!-- Other head content -->
    
    <!-- Rivulet Lead Tracking Script -->
    <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
</head>
<body>
    <!-- Your website content -->
    <form>
        <!-- Form fields -->
    </form>
</body>
</html>
```

#### Option B: Add via CMS/Template System

- **WordPress**: Add to `header.php` or use a plugin like "Insert Headers and Footers"
- **Shopify**: Add to `theme.liquid` in the `<head>` section
- **Wix/Squarespace**: Use the "Custom Code" section
- **Custom HTML**: Add directly to your template's `<head>`

---

### Step 3: Verify the Script is Loading

1. **Open your website in a browser**
2. **Open Developer Tools** (F12 or Right-click → Inspect)
3. **Go to Console tab**
4. **Look for this message**: `Rivulet: Tracking initialized for X form(s)`
   - ✅ If you see this, the script is working!
   - ❌ If you don't see it, check:
     - Is the script tag in the `<head>`?
     - Is the URL correct? (check for typos)
     - Are there any console errors?

---

### Step 4: Test Form Submission

1. **Fill out and submit a form** on your website
2. **Check the browser console** for:
   - ✅ `Rivulet: Lead captured successfully` = Working!
   - ❌ `Rivulet: Error capturing lead` = Check the error message

3. **Check your Dashboard**
   - Go to **Leads** page in your admin panel
   - You should see the submitted form data

---

## 🔧 Troubleshooting

### Script Not Loading

**Problem**: No "Rivulet: Tracking initialized" message in console

**Solutions**:
1. Check the script URL is correct
2. Verify the token is correct (check in Websites page)
3. Check browser console for 404 errors
4. Ensure your backend server is running
5. Check CORS settings if using a different domain

### Form Submissions Not Being Captured

**Problem**: Form submits but no lead appears in dashboard

**Check**:
1. **Browser Console** - Look for error messages
2. **Network Tab** - Check if POST request to `/api/leads/submit/{token}/` is being made
3. **Backend Logs** - Check Django console for errors
4. **Form has fields with `name` attributes** - The script needs named fields

**Common Issues**:
- Form fields don't have `name` attributes (only `id`)
- Form uses AJAX submission (script may not catch it)
- Form redirects immediately (request might not complete)
- CORS blocking the request

### Testing Locally

If testing on `localhost`:

1. **Make sure your backend is running**: `python manage.py runserver`
2. **Use the correct URL**: `http://localhost:8000/embed.js?token=YOUR_TOKEN`
3. **Test on the same domain** or configure CORS properly

### Testing on Production

1. **Update the script URL** to your production domain:
   ```html
   <script src="https://yourdomain.com/embed.js?token=YOUR_TOKEN"></script>
   ```

2. **Ensure HTTPS** if your website uses HTTPS

3. **Check CORS settings** in `settings.py`:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "https://yourwebsite.com",
       # Add your website domain
   ]
   ```

---

## 📝 Important Notes

1. **Token is Website-Specific**: Each website has its own token. Use the correct token for each website.

2. **Script Works on All Forms**: Once added, the script automatically tracks ALL forms on the page.

3. **No Form Detection Required**: The script works even if you couldn't auto-detect the form. It captures any form submission.

4. **Form Fields Need Names**: Make sure your form fields have `name` attributes:
   ```html
   <!-- ✅ Good -->
   <input type="text" name="email" />
   
   <!-- ❌ Won't work -->
   <input type="text" id="email" />
   ```

5. **Multiple Forms**: The script handles multiple forms on the same page automatically.

---

## 🧪 Quick Test

Create a simple test HTML file:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Test Form</title>
    <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
</head>
<body>
    <h1>Test Form</h1>
    <form method="post" action="/submit">
        <input type="text" name="name" placeholder="Name" required>
        <input type="email" name="email" placeholder="Email" required>
        <textarea name="message" placeholder="Message"></textarea>
        <button type="submit">Submit</button>
    </form>
</body>
</html>
```

1. Replace `YOUR_TOKEN` with your actual token
2. Open this file in a browser
3. Submit the form
4. Check your Leads dashboard

---

## ✅ Verification Checklist

- [ ] Script tag added to `<head>` section
- [ ] Token is correct (matches the one in your dashboard)
- [ ] Backend server is running
- [ ] Console shows "Rivulet: Tracking initialized"
- [ ] Form fields have `name` attributes
- [ ] Test submission shows "Lead captured successfully" in console
- [ ] Lead appears in dashboard

---

## 🆘 Still Not Working?

1. **Check Browser Console** for specific error messages
2. **Check Network Tab** to see if the API request is being made
3. **Check Django Console** for backend errors
4. **Verify Token**: Go to Websites page and confirm the token matches
5. **Check Form Structure**: Ensure form has proper HTML structure

If issues persist, check the "Errors" section in your dashboard for detailed error logs.

