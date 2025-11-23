# Troubleshooting: Form Not Saving Data

## Quick Checklist

### 1. Check Browser Console (F12)
Open Developer Tools → Console tab and look for:

✅ **Good signs:**
- `Rivulet: Script loaded with token: ...`
- `Rivulet: Found X form(s) on this page`
- `Rivulet: Tracking initialized for X form(s)`
- `Rivulet: Form submission detected`
- `Rivulet: Lead captured successfully!`

❌ **Error signs:**
- `Rivulet: Token is required` - Token not set correctly
- `Rivulet: No forms found` - No `<form>` tags on page
- `Failed to fetch` - CORS or network issue
- `404 Not Found` - Wrong API URL or token
- `403 Forbidden` - CORS blocking the request

### 2. Check Network Tab
Open Developer Tools → Network tab:
1. Submit the form
2. Look for a POST request to `/api/leads/submit/{token}/`
3. Check:
   - **Status**: Should be `201 Created` (success) or `404/500` (error)
   - **Response**: Should show `{"success": true, ...}`

### 3. Check Backend Server
Make sure Django server is running:
```bash
cd backend
python manage.py runserver
```

Check the Django console for:
- Request logs
- Error messages
- Lead creation logs

### 4. Verify Token
1. Go to your dashboard → Websites
2. Check the token matches what's in your HTML file
3. Token should be exactly the same (case-sensitive)

### 5. Check Database
Verify the lead was created:
- Go to Leads page in dashboard
- Or check Django admin: `http://localhost:8000/admin/leads/lead/`

---

## Common Issues & Solutions

### Issue 1: "No active forms found for this website"

**Solution:** The system now auto-creates a form if none exists. But you can also:
1. Go to Websites → Manage Forms
2. Click "Add Form Manually"
3. Enter any URL (e.g., `http://localhost`)

### Issue 2: CORS Error

**Symptoms:** `Access-Control-Allow-Origin` error in console

**Solution:** 
- Make sure `DEBUG = True` in `settings.py` (allows all origins)
- Or add your test domain to `CORS_ALLOWED_ORIGINS`

### Issue 3: Script Not Loading

**Symptoms:** No "Rivulet: Script loaded" message

**Check:**
1. Script URL is correct: `http://localhost:8000/embed.js?token=...`
2. Backend server is running
3. Token is correct
4. No 404 errors in Network tab

### Issue 4: Form Submits But No Data Saved

**Check:**
1. Browser console for errors
2. Network tab - is the POST request being made?
3. Django console - any errors?
4. Check "Errors" section in dashboard for submission errors

### Issue 5: Form Fields Not Captured

**Cause:** Form fields don't have `name` attributes

**Solution:** Make sure all form fields have `name` attributes:
```html
<!-- ✅ Good -->
<input type="text" name="email" />

<!-- ❌ Bad - won't be captured -->
<input type="text" id="email" />
```

---

## Testing Steps

### Step 1: Verify Script Loads
1. Open test-form.html in browser
2. Open Console (F12)
3. Should see: `Rivulet: Script loaded with token: ...`

### Step 2: Verify Form Detection
1. Should see: `Rivulet: Found 1 form(s) on this page`
2. Should see: `Rivulet: Tracking initialized for 1 form(s)`

### Step 3: Test Submission
1. Fill out the form
2. Click Submit
3. Check console for:
   - `Rivulet: Form submission detected`
   - `Rivulet: Sending data to: ...`
   - `Rivulet: Lead captured successfully!`

### Step 4: Verify in Dashboard
1. Go to Leads page
2. Should see the submitted form data

---

## Debug Commands

### Test API Endpoint Directly
```bash
# Test if token is valid
curl -X POST http://localhost:8000/api/leads/submit/YOUR_TOKEN/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com"}'
```

### Check Database
```bash
# Django shell
python manage.py shell

# Then in shell:
from leads.models import Lead
from websites.models import Website

# Check website
website = Website.objects.get(token='YOUR_TOKEN')
print(f"Website: {website.name}")

# Check forms
forms = website.forms.all()
print(f"Forms: {forms.count()}")

# Check leads
leads = Lead.objects.filter(form__website=website)
print(f"Leads: {leads.count()}")
for lead in leads:
    print(f"Lead {lead.id}: {lead.data}")
```

---

## Still Not Working?

1. **Check Django Console** - Look for error messages
2. **Check Browser Console** - Look for JavaScript errors
3. **Check Network Tab** - See if request is being made
4. **Check Errors Dashboard** - Go to Leads → Errors section
5. **Verify Token** - Make sure it matches exactly

Share the error messages you see and we can fix it!

