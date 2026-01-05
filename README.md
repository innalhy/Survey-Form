## Health Check Survey Form

### Tech Stack:

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML5, CSS3 (custom styles, no frameworks)
- **Fonts**: Google Fonts (Poppins)

### Features:

**1. Responsive Design:**
- Fully adaptive layout that works perfectly on desktop, tablet, and mobile devices.
- Media queries adjust padding, font sizes, and form layout for optimal viewing at all breakpoints.

**2. Semantic UI with Background Overlay:**
- Full-screen background image with dark gradient overlay for visual depth.
- Glassmorphic semi-transparent cards using `backdrop-filter: blur()` and alpha backgrounds.

**3. Interactive Form:**
- Required field validation (name, email, gender, education).
- Radio buttons, checkboxes, dropdowns, and textarea for comprehensive health survey questions.
- Clean, spacious form controls with consistent styling.

**4. Secure Data Storage:**
- All submissions saved to MySQL database.
- Proper handling of multi-select fields (e.g., conditions, channels) using comma-joined strings.

**5. Confirmation Page:**
- Dedicated success page after submission.
- Styled buttons: light gray primary ("Take Survey Again") and green secondary ("View All Responses").
- Matching design language with main form.

**6. Secure Configuration:**
- Sensitive database credentials stored in local `config.py` (ignored via `.gitignore`).
- Fallback support for environment variables in production.

**7. Code Structure:**
- Separation of concerns: routes for serving files, form handling, and database operations.
- No hardcoded secrets in version control.

**8. Accessibility & Best Practices:**
- Semantic HTML structure.
- Proper form labels and associations.
- High contrast text on dark backgrounds.
- Smooth hover transitions and focus states.

## Local Setup Instructions

Follow these steps to run the project on your computer.

### 1. Prerequisites

- Python 3.7 or higher
- MySQL server running locally
- Git (optional, for cloning)

### 2. Clone the Repository

```bash
git clone https://github.com/yourusername/health-check-survey-form.git
cd health-check-survey-form
```

### 3. Install Dependencies
```bash
pip install flask mysql-connector-python
```

### 4. Set Up MySQL Database

1. Log into MySQL:
```bash
mysql -u root -p
```

2. Create the database and user
```sql
CREATE DATABASE survey_db;
CREATE USER 'survey_user'@'localhost' IDENTIFIED BY 'pwd';
GRANT ALL PRIVILEGES ON survey_db.* TO 'survey_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

3. The app will use the `responses` table automatically on first submission.