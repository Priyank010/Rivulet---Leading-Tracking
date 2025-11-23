# Rivulet - Lead Tracking & Management System
## Complete Documentation

---

## 📚 Table of Contents

1. [System Overview](#system-overview)
2. [Backend Architecture](#backend-architecture)
3. [Frontend Architecture](#frontend-architecture)
4. [Complete Setup Guide](#complete-setup-guide)
5. [Step-by-Step Workflow](#step-by-step-workflow)
6. [Platform-Specific Instructions](#platform-specific-instructions)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 System Overview

Rivulet is a lead tracking system that allows you to:
- Register websites and automatically generate tracking tokens
- Detect forms on websites (automatic or manual)
- Capture form submissions from any external website
- View and manage leads in a dashboard
- Analyze lead data with analytics

**How It Works:**
1. Admin adds a website → System generates unique token
2. Admin registers forms (auto-detect or manual)
3. Admin gets embed script with token
4. Script is added to external website
5. Script automatically captures all form submissions
6. Leads appear in admin dashboard

---

## 🏗️ Backend Architecture

### Technology Stack
- **Framework**: Django 4.2 with Django REST Framework
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT (JSON Web Tokens)
- **APIs**: RESTful API endpoints

### Project Structure
```
backend/
├── accounts/          # User authentication
│   ├── models.py      # Custom User model
│   ├── views.py       # Login, Register, Profile endpoints
│   └── serializers.py # User serialization
├── websites/          # Website and form management
│   ├── models.py      # Website, Form models
│   ├── views.py       # Website CRUD, form detection
│   └── serializers.py # Website/Form serialization
├── leads/             # Lead capture and management
│   ├── models.py      # Lead, SubmissionError models
│   ├── views.py       # Lead capture, analytics, embed.js
│   └── serializers.py # Lead serialization
└── rivulet/           # Project settings
    ├── settings.py     # Django configuration
    └── urls.py         # URL routing
```

### Key Backend Features

#### 1. Authentication System
- **Endpoint**: `/api/auth/register/` - User registration
- **Endpoint**: `/api/auth/login/` - User login
- **Endpoint**: `/api/auth/me/` - Get current user
- **Method**: JWT tokens for secure authentication

#### 2. Website Management
- **Endpoint**: `/api/websites/` - CRUD operations for websites
- **Auto-generates token** when website is created
- **Token format**: 24-character alphanumeric string

#### 3. Form Detection
- **Auto-detect**: `/api/websites/{id}/detect_forms/`
  - Fetches website HTML
  - Scans for `<form>` elements
  - Extracts all input fields
  - Saves form configuration
  
- **Manual**: `/api/websites/{id}/add_form_manual/`
  - Admin provides form URL
  - System fetches and extracts fields
  - Saves form configuration

#### 4. Lead Capture
- **Token-based**: `/api/leads/submit/{token}/`
  - Public endpoint (no auth required)
  - Accepts form data via POST
  - Auto-creates form if none exists
  - Stores lead in database

#### 5. Embed Script
- **Endpoint**: `/embed.js?token={token}`
  - Serves JavaScript code
  - Token embedded in script
  - Automatically tracks all forms on page
  - Sends data to capture endpoint

#### 6. Lead Management
- **Endpoint**: `/api/leads/` - List and filter leads
- **Endpoint**: `/api/leads/analytics/` - Get analytics data
- **Filters**: By form, date range

---

## 🎨 Frontend Architecture

### Technology Stack
- **Framework**: Vue.js 3 with Composition API
- **State Management**: Pinia
- **Routing**: Vue Router
- **HTTP Client**: Axios
- **Build Tool**: Vite

### Project Structure
```
frontend/
├── src/
│   ├── views/         # Page components
│   │   ├── Login.vue
│   │   ├── Register.vue
│   │   ├── Dashboard.vue
│   │   ├── Websites.vue
│   │   ├── Forms.vue
│   │   ├── Leads.vue
│   │   └── Analytics.vue
│   ├── components/    # Reusable components
│   │   └── Navbar.vue
│   ├── stores/        # Pinia stores
│   │   └── auth.js
│   ├── services/      # API services
│   │   └── api.js
│   └── router/        # Vue Router
│       └── index.js
```

### Key Frontend Features

#### 1. Authentication Pages
- **Login**: Email/password authentication
- **Register**: User registration with validation
- **Auto-redirect**: Logged-in users redirected to dashboard

#### 2. Dashboard
- **Overview**: Total websites, forms, leads
- **Recent Leads**: Last 5 submissions
- **Quick Stats**: Today's leads count

#### 3. Websites Management
- **List View**: All websites with token display
- **Add Website**: Modal form to add new website
- **Token Display**: Shows unique token for each website
- **Manage Forms**: Link to forms page

#### 4. Forms Management
- **Auto-Detect**: Button to scan website for forms
- **Manual Add**: Form to add form by URL
- **Form List**: Shows all detected forms with fields
- **Get Embed Code**: Button to get script snippet
- **Toggle Active**: Enable/disable form tracking

#### 5. Leads View
- **List View**: All captured leads
- **Filters**: By form, date range
- **Field Display**: Shows all captured form data
- **Pagination**: Navigate through leads

#### 6. Analytics
- **Total Leads**: Overall count
- **Today's Leads**: Current day count
- **Leads per Form**: Breakdown by form
- **Leads per Day/Week**: Time-based trends

---

## 🚀 Complete Setup Guide

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

#### Step 1: Navigate to Backend
```bash
cd backend
```

#### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### Step 5: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

#### Step 6: Start Development Server
```bash
python manage.py runserver
```

✅ Backend running on `http://localhost:8000`

### Frontend Setup

#### Step 1: Navigate to Frontend
```bash
cd frontend
```

#### Step 2: Install Dependencies
```bash
npm install
```

#### Step 3: Start Development Server
```bash
npm run dev
```

✅ Frontend running on `http://localhost:5173`

---

## 📝 Step-by-Step Workflow

### Step 1: Admin Registration & Login

#### 1.1 Register New Account
1. Open browser: `http://localhost:5173`
2. Click **"Register"** link
3. Fill in registration form:
   - **Email**: `admin@example.com`
   - **Username**: `admin`
   - **Password**: `yourpassword`
   - **Confirm Password**: `yourpassword`
   - **First Name** (optional)
   - **Last Name** (optional)
4. Click **"Register"**
5. You'll be automatically logged in and redirected to dashboard

#### 1.2 Login (If Already Registered)
1. Click **"Login"** link
2. Enter email and password
3. Click **"Login"**
4. Redirected to dashboard

**Backend Process:**
- `POST /api/auth/register/` - Creates user account
- `POST /api/auth/login/` - Authenticates and returns JWT token
- Token stored in localStorage for subsequent requests

---

### Step 2: Add a Website

#### 2.1 Navigate to Websites Page
1. Click **"Websites"** in the navigation menu
2. You'll see the websites list (empty initially)

#### 2.2 Add New Website
1. Click **"Add Website"** button (top right)
2. Fill in the form:
   - **Website URL**: `https://example.com` (or any URL)
   - **Website Name**: `My Website` (optional)
3. Click **"Add Website"**

**What Happens:**
- Website is saved to database
- **Unique token is automatically generated** (e.g., `6avzljRjk07xrQVBXcpuDPZN`)
- Token is displayed on the website card
- Token is unique and cannot be changed

**Backend Process:**
- `POST /api/websites/` - Creates website record
- `Website.save()` method auto-generates token if not set
- Token is 24 characters, URL-safe, unique

#### 2.3 View Website Details
- Website card shows:
  - Website name/URL
  - **Token** (copy this for embed script)
  - Form count
  - Action buttons

---

### Step 3: Register Forms

You can register forms in two ways:

#### Option A: Auto-Detect Forms (Preferred)

**When to Use:**
- Website is publicly accessible
- You want to quickly detect all forms
- Website doesn't block automated requests

**Steps:**
1. Go to **Websites** page
2. Click **"Manage Forms"** on your website
3. Click **"Auto Detect Forms"** button
4. System will:
   - Fetch the website HTML
   - Scan for all `<form>` elements
   - Extract input fields (input, select, textarea)
   - Save detected forms
5. Review detected forms and their fields
6. Forms are automatically saved and activated

**Backend Process:**
- `POST /api/websites/{id}/detect_forms/`
- Fetches website URL using `requests` library
- Parses HTML with BeautifulSoup
- Extracts form fields and their attributes
- Creates Form records with field configuration

**Note:** Some websites may block automated requests (403 error). Use manual method in that case.

#### Option B: Manual Form Registration

**When to Use:**
- Auto-detect fails (403, timeout, etc.)
- Website requires authentication
- You want to register a specific form URL

**Steps:**
1. Go to **Websites** → **Manage Forms**
2. Click **"Add Form Manually"** button
3. Fill in:
   - **Form URL**: `https://example.com/contact` (the page containing the form)
   - **Form Name**: `Contact Form` (optional)
4. Click **"Add Form"**
5. System will:
   - Fetch the form page HTML
   - Extract form fields
   - Save the form configuration

**Backend Process:**
- `POST /api/websites/{id}/add_form_manual/`
- Fetches the provided form URL
- Parses HTML to find form element
- Extracts all input fields
- Creates Form record

**Important:** Even if form detection fails, the embed script will still work! It captures submissions regardless of whether forms are pre-registered.

---

### Step 4: Get Embed Script

#### 4.1 Get the Script Snippet
1. Go to **Websites** → **Manage Forms**
2. Find the form you want to track
3. Click **"Get Embed Code"** button
4. A modal will show the script tag:
   ```html
   <script src="http://localhost:8000/embed.js?token=6avzljRjk07xrQVBXcpuDPZN"></script>
   ```
5. Click **"Copy to Clipboard"** or manually copy it

**Alternative:** You can also construct it manually:
```html
<script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
```
Replace `YOUR_TOKEN` with the token from your website card.

**Backend Process:**
- `GET /api/leads/embed/{form_id}/` - Returns embed snippet
- Script URL includes the website token
- Token is used to identify which website the submission belongs to

---

### Step 5: Add Script to Your Website

#### 5.1 For Testing (Local HTML File)

**Using npx serve (Recommended):**
1. Open terminal in your project root
2. Run: `npx serve .`
3. You'll get a URL like: `http://localhost:3000`
4. Navigate to your HTML file: `http://localhost:3000/backend/websites/test-form.html`
5. The script will load from your backend

**Or simply:**
1. Open `backend/websites/test-form.html` directly in browser
2. Update the token in the script tag
3. Test form submission

#### 5.2 For Live Website

See [Platform-Specific Instructions](#platform-specific-instructions) below.

**General Steps:**
1. Open your website's HTML/template file
2. Find the `<head>` section
3. Add the script tag **before** the closing `</head>` tag:
   ```html
   <head>
       <!-- Your existing head content -->
       <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   </head>
   ```
4. Save the file
5. Upload to your server (if needed)

**Important:** 
- For production, replace `http://localhost:8000` with your production backend URL
- Use `https://` in production (not `http://`)

---

### Step 6: Test Form Submission

#### 6.1 Verify Script is Loading
1. Open your website/page in browser
2. Open **Developer Tools** (F12)
3. Go to **Console** tab
4. You should see:
   - `Rivulet: Script loaded with token: ...`
   - `Rivulet: Found X form(s) on this page`
   - `Rivulet: Tracking initialized for X form(s)`

✅ If you see these messages, the script is working!

#### 6.2 Submit a Form
1. Fill out the form on your website
2. Click **Submit**
3. Watch the console - you should see:
   - `Rivulet: Form submission detected`
   - `Rivulet: Sending data to: http://localhost:8000/api/leads/submit/...`
   - `Rivulet: Lead captured successfully!`

**What Happens:**
- Script intercepts form submission
- Collects all form field values
- Sends POST request to `/api/leads/submit/{token}/`
- Backend receives data and saves as Lead
- Form continues with normal submission (doesn't block)

**Backend Process:**
- `POST /api/leads/submit/{token}/` receives form data
- Finds website by token
- Finds or creates form record
- Creates Lead record with:
  - Form data (all field values)
  - Source IP
  - User agent
  - Referer URL
  - Timestamp

---

### Step 7: View Leads in Dashboard

#### 7.1 Navigate to Leads Page
1. Click **"Leads"** in navigation menu
2. You'll see all captured leads

#### 7.2 View Lead Details
- Each lead shows:
  - **Form Name**: Which form it came from
  - **Data**: All captured form fields and values
  - **Source IP**: Where the submission came from
  - **Date**: When it was submitted

#### 7.3 Filter Leads
- **Filter by Form**: Select form from dropdown
- **Filter by Date**: Select start and end dates
- **View All**: Clear filters to see all leads

**Backend Process:**
- `GET /api/leads/` - Returns paginated list of leads
- Filters applied via query parameters
- Only shows leads from user's websites

---

### Step 8: View Analytics

#### 8.1 Navigate to Analytics Page
1. Click **"Analytics"** in navigation menu
2. View various analytics:

**Available Analytics:**
- **Total Leads**: Overall count of all leads
- **Today's Leads**: Leads submitted today
- **Leads per Form**: Breakdown showing how many leads each form has
- **Leads per Day**: Last 30 days trend
- **Leads per Week**: Last 12 weeks trend

**Backend Process:**
- `GET /api/leads/analytics/` - Aggregates lead data
- Uses Django ORM aggregations
- Groups by form, day, week
- Returns JSON data for frontend charts

---

## 🌐 Platform-Specific Instructions

### WordPress

#### Method 1: Using Plugin (Easiest)

1. **Install Plugin:**
   - Go to **Plugins → Add New**
   - Search for: **"Insert Headers and Footers"**
   - Install and activate

2. **Add Script:**
   - Go to **Settings → Insert Headers and Footers**
   - Paste script in **"Scripts in Header"** box:
     ```html
     <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
     ```
   - Click **"Save"**

3. **Test:**
   - Visit your WordPress site
   - Open console (F12)
   - Should see Rivulet initialization message
   - Submit a form and check dashboard

#### Method 2: Edit Theme Files

1. **Access Theme Editor:**
   - Go to **Appearance → Theme Editor**
   - Select **`header.php`** from file list

2. **Add Script:**
   - Find `</head>` tag
   - Add script **before** `</head>`:
     ```html
     <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
     </head>
     ```

3. **Save:**
   - Click **"Update File"**
   - Script will be added to all pages

**Note:** Theme edits are lost when theme updates. Use child theme or plugin method.

#### Method 3: Functions.php (Advanced)

1. **Edit Functions:**
   - Go to **Appearance → Theme Editor**
   - Select **`functions.php`**

2. **Add Code:**
   ```php
   function add_rivulet_tracking() {
       ?>
       <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
       <?php
   }
   add_action('wp_head', 'add_rivulet_tracking');
   ```

3. **Save File**

---

### Shopify

#### Step 1: Access Theme Code
1. Login to Shopify Admin
2. Go to **Online Store → Themes**
3. Click **"..." (three dots)** → **"Edit code"**

#### Step 2: Edit theme.liquid
1. In left sidebar, find **"Layout"** section
2. Click **`theme.liquid`**
3. Find `</head>` tag (usually near top)

#### Step 3: Add Script
1. Add script **before** `</head>`:
   ```html
   <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   </head>
   ```

2. Click **"Save"** (top right)

#### Step 4: Test
1. Visit your Shopify store
2. Open console (F12)
3. Check for Rivulet messages
4. Test form submission (contact form, newsletter, etc.)

**Note:** 
- Script will track all forms on your store
- Works with contact forms, newsletter signups, etc.
- For production, use your production backend URL

---

### Wix

#### Step 1: Access Custom Code
1. Login to Wix Editor
2. Click **Settings** (gear icon)
3. Go to **Custom Code**

#### Step 2: Add Script
1. Click **"+ Add Custom Code"**
2. Paste script:
   ```html
   <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   ```
3. Set options:
   - **Where to add code**: **Head**
   - **Apply to**: **All Pages** (or specific pages)
4. Click **"Apply"**

#### Step 3: Publish
1. Click **"Publish"** button
2. Visit your live site
3. Test form submission

---

### Squarespace

#### Step 1: Access Code Injection
1. Login to Squarespace
2. Go to **Settings → Advanced → Code Injection**

#### Step 2: Add Header Code
1. Paste script in **"Header"** section:
   ```html
   <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   ```
2. Click **"Save"**

#### Step 3: Test
1. Visit your site
2. Check console for Rivulet messages
3. Test form submission

---

### Custom HTML/Static Site

#### Step 1: Open HTML File
1. Open your HTML file in code editor
2. Find `<head>` section

#### Step 2: Add Script
```html
<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
    <!-- Other head content -->
    
    <!-- Rivulet Lead Tracking -->
    <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
</head>
<body>
    <!-- Your content -->
    <form>
        <!-- Form fields -->
    </form>
</body>
</html>
```

#### Step 3: Save and Test
1. Save the file
2. Open in browser
3. Test form submission

---

### React/Next.js

#### Next.js (App Router)

Edit `app/layout.tsx`:
```tsx
export default function RootLayout({ children }) {
  return (
    <html>
      <head>
        <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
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
        <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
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
    <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
</head>
```

---

## 🔍 Complete Workflow Example

### Scenario: Tracking a Contact Form on a Live Website

#### Step 1: Setup Backend
```bash
cd backend
python manage.py runserver
# Backend running on http://localhost:8000
```

#### Step 2: Setup Frontend
```bash
cd frontend
npm run dev
# Frontend running on http://localhost:5173
```

#### Step 3: Login to Dashboard
1. Open `http://localhost:5173`
2. Login with your credentials
3. You're now on the dashboard

#### Step 4: Add Website
1. Click **"Websites"** → **"Add Website"**
2. Enter:
   - URL: `https://mywebsite.com`
   - Name: `My Website`
3. Click **"Add Website"**
4. **Token generated**: `6avzljRjk07xrQVBXcpuDPZN` (copy this!)

#### Step 5: Register Form (Manual Method)
1. Click **"Manage Forms"** on your website
2. Click **"Add Form Manually"**
3. Enter:
   - Form URL: `https://mywebsite.com/contact`
   - Form Name: `Contact Form`
4. Click **"Add Form"**
5. System fetches and extracts form fields
6. Form is saved and activated

#### Step 6: Get Embed Code
1. On Forms page, click **"Get Embed Code"**
2. Copy the script:
   ```html
   <script src="http://localhost:8000/embed.js?token=6avzljRjk07xrQVBXcpuDPZN"></script>
   ```

#### Step 7: Add to Live Website
1. Login to your website's CMS (WordPress, Shopify, etc.)
2. Add script to `<head>` section (see platform instructions above)
3. Save and publish

#### Step 8: Test
1. Visit your live website
2. Open console (F12)
3. Should see: `Rivulet: Tracking initialized`
4. Fill out and submit contact form
5. Check console: `Rivulet: Lead captured successfully!`

#### Step 9: View Lead
1. Go back to dashboard: `http://localhost:5173`
2. Click **"Leads"** in navigation
3. You'll see the submitted form data:
   - Name: [submitted name]
   - Email: [submitted email]
   - Message: [submitted message]
   - Date: [submission timestamp]

#### Step 10: View Analytics
1. Click **"Analytics"** in navigation
2. See:
   - Total leads count
   - Leads per form
   - Daily/weekly trends

---

## 🧪 Testing Workflow (Using npx serve)

This is the recommended testing method as it simulates a real website environment.

### Step 1: Start Backend Server
```bash
cd backend
python manage.py runserver
```
✅ Backend running on `http://localhost:8000`

### Step 2: Login and Add Website
1. Open `http://localhost:5173` (frontend)
2. Login to dashboard
3. Go to **Websites** → **Add Website**
4. Enter:
   - URL: `http://localhost:3000` (or any test URL)
   - Name: `Test Website`
5. Click **Add Website**
6. **Copy the generated token** (e.g., `6avzljRjk07xrQVBXcpuDPZN`)

### Step 3: Register Form (Manual Method)
1. Click **"Manage Forms"** on your website
2. Click **"Add Form Manually"**
3. Enter:
   - Form URL: `http://localhost:3000/backend/websites/test-form.html`
   - Form Name: `Test Form`
4. Click **"Add Form"**
5. System will fetch the form and extract fields
6. Form is saved and ready

**Note:** You can skip this step - the system will auto-create a form when it receives the first submission.

### Step 4: Update Test Form with Token
1. Open `backend/websites/test-form.html`
2. Find the script tag:
   ```html
   <script src="http://localhost:8000/embed.js?token=YOUR_TOKEN"></script>
   ```
3. Replace `YOUR_TOKEN` with the token you copied (e.g., `6avzljRjk07xrQVBXcpuDPZN`)
4. Save the file

### Step 5: Serve Test File with npx serve
1. Open terminal in **project root** (not backend or frontend folder)
2. Run: `npx serve .`
3. You'll see output:
   ```
   ┌─────────────────────────────────────────┐
   │                                         │
   │   Serving!                              │
   │                                         │
   │   - Local:    http://localhost:3000    │
   │   - Network:  http://192.168.x.x:3000  │
   │                                         │
   └─────────────────────────────────────────┘
   ```

### Step 6: Access Test Form
1. Open browser: `http://localhost:3000`
2. Navigate to: `http://localhost:3000/backend/websites/test-form.html`
   - Or browse the file structure and click on `test-form.html`

### Step 7: Test Form Submission
1. **Open Developer Tools** (F12) → **Console** tab
2. You should see:
   - `Rivulet: Script loaded with token: 6avzljRjk07xrQVBXcpuDPZN`
   - `Rivulet: Found 1 form(s) on this page`
   - `Rivulet: Tracking initialized for 1 form(s)`
3. **Fill out the form:**
   - Name: `John Doe`
   - Last Name: `Smith`
   - Phone: `1234567890`
   - Message: `This is a test message`
4. **Click "Submit Form"**
5. **Watch console** - you should see:
   - `Rivulet: Form submission detected`
   - `Rivulet: Sending data to: http://localhost:8000/api/leads/submit/6avzljRjk07xrQVBXcpuDPZN/`
   - `Rivulet: Lead captured successfully!`

### Step 8: Verify Lead in Dashboard
1. Go back to dashboard: `http://localhost:5173`
2. Click **"Leads"** in navigation
3. You should see the submitted form data:
   - **Form**: Test Form (or Auto-captured Form)
   - **Data**: 
     - fname: John Doe
     - lname: Smith
     - phone: 1234567890
     - message: This is a test message
   - **Date**: Current timestamp

### Step 9: View Analytics
1. Click **"Analytics"** in navigation
2. See:
   - Total leads count
   - Today's leads
   - Leads per form
   - Daily/weekly trends

**Why use npx serve?**
- ✅ Serves files over HTTP (not `file://` protocol)
- ✅ Avoids CORS issues
- ✅ More realistic testing environment
- ✅ Script can make API requests properly
- ✅ Simulates real website behavior

**Alternative:** You can also open `test-form.html` directly in browser, but `npx serve` is recommended for better testing.

---

## 🔧 Troubleshooting

### Issue: Script Not Loading

**Symptoms:**
- No "Rivulet: Script loaded" message in console
- 404 error in Network tab

**Solutions:**
1. Check script URL is correct
2. Verify backend server is running
3. Check token is correct (exact match)
4. Verify embed.js endpoint is accessible:
   ```bash
   curl http://localhost:8000/embed.js?token=YOUR_TOKEN
   ```

### Issue: Form Submissions Not Captured

**Symptoms:**
- Form submits but no lead in dashboard
- No "Lead captured" message in console

**Check:**
1. **Browser Console** - Look for error messages
2. **Network Tab** - Is POST request being made?
3. **Form Fields** - Do they have `name` attributes?
4. **Django Console** - Any backend errors?
5. **Errors Dashboard** - Check Leads → Errors section

**Common Causes:**
- Form fields missing `name` attributes
- CORS blocking the request
- Token mismatch
- Backend server not running
- Network connectivity issues

### Issue: CORS Error

**Error:** `Access-Control-Allow-Origin` blocked

**Solution:**
1. Check `settings.py`:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:3000",  # Add your test domain
       "https://your-live-site.com",  # Add production domain
   ]
   ```
2. Restart Django server
3. Clear browser cache

### Issue: "No active forms found"

**Solution:**
- The system now auto-creates a form if none exists
- But you can also manually add a form:
  1. Go to Websites → Manage Forms
  2. Click "Add Form Manually"
  3. Enter any URL

### Issue: Token Not Found

**Error:** "Invalid token" or "Website not found"

**Solution:**
1. Verify token in dashboard matches script
2. Token is case-sensitive
3. Check for extra spaces or characters
4. Regenerate by deleting and recreating website

---

## 📊 Data Flow Diagram

```
User Submits Form
       ↓
Embed Script Intercepts (JavaScript)
       ↓
Collects Form Data
       ↓
POST to /api/leads/submit/{token}/
       ↓
Backend Finds Website by Token
       ↓
Finds/Creates Form Record
       ↓
Creates Lead Record
       ↓
Saves to Database
       ↓
Returns Success Response
       ↓
Lead Appears in Dashboard
```

---

## 🔐 Security Considerations

### Development
- `DEBUG = True` allows detailed errors
- CORS allows all origins (for testing)
- Uses SQLite database

### Production
- Set `DEBUG = False`
- Use strong `SECRET_KEY`
- Configure `ALLOWED_HOSTS`
- Use PostgreSQL or MySQL
- Enable HTTPS
- Configure CORS for specific domains only
- Set up proper logging
- Use environment variables for secrets

---

## 📈 Best Practices

1. **Test First**: Always test on staging before production
2. **Monitor Errors**: Check Errors section regularly
3. **Backup Data**: Regular database backups
4. **Token Security**: Don't expose tokens publicly
5. **HTTPS**: Always use HTTPS in production
6. **CORS**: Only allow trusted domains
7. **Form Fields**: Ensure all fields have `name` attributes

---

## 🎓 Understanding the System

### How Token Works
- Token is unique identifier for each website
- Embedded in script URL: `embed.js?token=ABC123`
- Backend uses token to find which website submission belongs to
- Token is auto-generated, cannot be manually set

### How Form Detection Works
- **Auto-detect**: Fetches HTML, parses with BeautifulSoup, finds `<form>` tags
- **Manual**: Admin provides URL, system fetches and extracts
- Field extraction: Finds all `input`, `select`, `textarea` with `name` attributes
- Stores field configuration in JSON format

### How Lead Capture Works
- Script listens to `submit` events on all forms
- Collects data using `FormData` API
- Sends async POST request to backend
- Doesn't block original form submission
- Backend saves data as Lead record

### How Analytics Works
- Aggregates Lead records using Django ORM
- Groups by form, day, week
- Uses database queries for performance
- Returns JSON for frontend visualization

---

## 📞 Support

For issues or questions:
1. Check browser console for errors
2. Check Django console for backend errors
3. Review this documentation
4. Check `TROUBLESHOOTING.md` for common issues

---

## 🎉 You're All Set!

Your lead tracking system is now ready to capture leads from any website. Just:
1. Add websites
2. Get embed codes
3. Add to your sites
4. Start tracking leads!

Happy tracking! 🚀

