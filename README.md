# Rivulet - Lead Tracking & Management System

A full-stack platform for tracking and managing leads from external websites. Admins can register websites, detect forms automatically or manually, capture form submissions, and view analytics.

**📖 For complete documentation, see [DOCUMENTATION.md](./DOCUMENTATION.md)**

## 🏗️ Architecture

### Backend (Django REST Framework)
- **Framework**: Django 4.2 with Django REST Framework
- **Authentication**: JWT (JSON Web Tokens) using `djangorestframework-simplejwt`
- **Database**: SQLite (can be upgraded to PostgreSQL for production)
- **Apps**:
  - `accounts`: User authentication and management
  - `websites`: Website registration and form detection
  - `leads`: Lead capture, storage, and analytics

### Frontend (Vue.js 3)
- **Framework**: Vue.js 3 with Composition API
- **State Management**: Pinia
- **Routing**: Vue Router
- **HTTP Client**: Axios
- **Build Tool**: Vite

### Lead Capture Methods

The system supports three methods for capturing leads from external websites:

1. **JavaScript Snippet Injection** (Recommended)
   - Embed a script tag on the external website
   - Automatically intercepts form submissions
   - Sends data to the API before allowing original form submission

2. **Webhook Endpoint**
   - External websites POST form data to `/api/leads/capture/`
   - Requires `form_id` in the request body
   - Suitable for server-side integrations

3. **Custom Form Action URL**
   - Point form `action` attribute to the capture endpoint
   - System captures data and can redirect back
   - Works with any HTML form

## 📦 Features

### Core Functionality
- ✅ Admin signup and login with JWT authentication
- ✅ Website registration (multiple websites per admin)
- ✅ Automatic form detection (scans website HTML)
- ✅ Manual form registration (by URL)
- ✅ Lead capture from external forms
- ✅ Lead management dashboard with filtering
- ✅ Analytics and insights:
  - Total leads per form
  - Leads per day/week
  - Conversion trends
  - Today's leads count

### Additional Features
- ✅ Form field extraction and configuration
- ✅ Form activation/deactivation
- ✅ Error logging for failed submissions
- ✅ Responsive UI design
- ✅ Real-time form detection

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser (optional, for Django admin):
```bash
python manage.py createsuperuser
```

6. Start the development server:
```bash
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📖 Usage Guide

### 1. Create an Account
- Navigate to the registration page
- Fill in your details and create an account
- You'll be automatically logged in

### 2. Add a Website
- Go to the "Websites" page
- Click "Add Website"
- Enter your website URL and optional name
- Click "Add Website"

### 3. Detect Forms

#### Automatic Detection
- Go to the website's forms page
- Click "Auto Detect Forms"
- The system will scan the website and detect all forms
- Review detected forms and their fields

#### Manual Registration
- Click "Add Form Manually"
- Enter the form URL (the page containing the form)
- Optionally provide a form name
- The system will fetch and extract form fields

### 4. Capture Leads

#### Method 1: JavaScript Snippet (Recommended)
1. Go to the form's page
2. Click "Get Embed Code"
3. Copy the generated script
4. Add it to your website before the closing `</body>` tag
5. The script will automatically capture form submissions

#### Method 2: Webhook
- Configure your external form to POST to: `http://your-api-url/api/leads/capture/`
- Include `form_id` in the request body along with form data

#### Method 3: Form Action
- Point your form's `action` attribute to: `http://your-api-url/api/leads/capture/`
- Include `form_id` as a hidden field or in the URL

### 5. View Leads
- Navigate to the "Leads" page
- Filter by form, date range, or view all
- See all captured form submissions with field data

### 6. View Analytics
- Go to the "Analytics" page
- View:
  - Total leads and today's leads
  - Leads per form
  - Leads per day (last 30 days)
  - Leads per week (last 12 weeks)

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `GET /api/auth/me/` - Get current user info

### Websites
- `GET /api/websites/` - List all websites
- `POST /api/websites/` - Create website
- `GET /api/websites/{id}/` - Get website details
- `DELETE /api/websites/{id}/` - Delete website
- `POST /api/websites/{id}/detect_forms/` - Auto-detect forms
- `POST /api/websites/{id}/add_form_manual/` - Manually add form

### Forms
- `GET /api/websites/forms/` - List all forms
- `GET /api/websites/forms/{id}/` - Get form details
- `POST /api/websites/forms/{id}/toggle_active/` - Toggle form status
- `DELETE /api/websites/forms/{id}/` - Delete form

### Leads
- `GET /api/leads/` - List leads (with filters)
- `GET /api/leads/{id}/` - Get lead details
- `GET /api/leads/analytics/` - Get analytics data
- `POST /api/leads/capture/` - Capture lead (public endpoint)
- `GET /api/leads/embed/{form_id}/` - Get embed script

### Errors
- `GET /api/leads/errors/` - List submission errors

## 🗄️ Database Schema

### User
- Custom user model with email as username
- Stores authentication and profile information

### Website
- Links to User (one-to-many)
- Stores URL and name
- Tracks creation/update timestamps

### Form
- Links to Website (one-to-many)
- Stores form URL, selector, and name
- Contains JSON field configuration
- Tracks detection method (auto/manual)
- Has active/inactive status

### Lead
- Links to Form (one-to-many)
- Stores form submission data as JSON
- Tracks source IP, user agent, referer
- Timestamped for analytics

### SubmissionError
- Tracks failed form submissions
- Stores error messages and submission data
- Useful for debugging integration issues

## 🔒 Security Considerations

- JWT tokens for authentication
- CORS configured for frontend origin
- Input validation on all endpoints
- SQL injection protection (Django ORM)
- XSS protection (Django templates)
- CSRF protection for state-changing operations

**Note**: For production deployment:
- Change `SECRET_KEY` in `settings.py`
- Set `DEBUG = False`
- Configure proper `ALLOWED_HOSTS`
- Use PostgreSQL or MySQL
- Set up HTTPS
- Configure proper CORS origins
- Add rate limiting
- Set up proper logging

## 🧪 Testing the System

1. **Register and Login**: Create an account and log in
2. **Add Website**: Add a test website (e.g., `https://example.com`)
3. **Detect Forms**: Use auto-detection or manual entry
4. **Test Lead Capture**: 
   - Get embed script for a form
   - Create a test HTML page with a form
   - Add the embed script
   - Submit the form and check the Leads page
5. **View Analytics**: Check the Analytics page for insights

## 📝 Notes

- Form detection works best with publicly accessible websites
- Some websites may block automated requests
- The embed script works with standard HTML forms
- For complex forms (AJAX submissions), webhook method is recommended
- All timestamps are in UTC

## 🛠️ Development

### Backend Development
- Django admin available at `/admin/` (requires superuser)
- API documentation can be added with `drf-yasg` or `drf-spectacular`
- Database migrations: `python manage.py makemigrations` then `python manage.py migrate`

### Frontend Development
- Hot module replacement enabled in Vite
- API proxy configured in `vite.config.js`
- State management with Pinia stores

## 📄 License

This project is open source and available for use.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

