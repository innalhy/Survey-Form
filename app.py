from flask import Flask, request, send_from_directory
import mysql.connector
import os

app = Flask(__name__)

# Import local config 
try:
    from config import MYSQL_CONFIG
    print("Loaded config from config.py (local development)")
except ImportError:
    # Fallback: Use environment variables 
    print("config.py not found – using environment variables")
    MYSQL_CONFIG = {
        'user': os.getenv('MYSQL_USER', 'survey_user'),
        'password': os.getenv('MYSQL_PASSWORD'),
        'host': os.getenv('MYSQL_HOST', 'localhost'),
        'database': os.getenv('MYSQL_DATABASE', 'survey_db'),
        'raise_on_warnings': True
    }

    # Safety check, prevent running without password in production
    if not MYSQL_CONFIG['password']:
        raise ValueError("MYSQL_PASSWORD environment variable is required in production!")
    
# Function to initialize the database, keep commented since the table exists

# def init_db():
#     conn = mysql.connector.connect(**MYSQL_CONFIG)
#     cursor = conn.cursor()
#     cursor.execute('''
#         CREATE TABLE IF NOT EXISTS responses (
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             name VARCHAR(255),
#             email VARCHAR(255),
#             age INT,
#             gender VARCHAR(50),
#             education VARCHAR(100),
#             smoke VARCHAR(50),
#             activity VARCHAR(50),
#             conditions TEXT,
#             stress VARCHAR(50),
#             channels TEXT,
#             comments TEXT
#         )
#     ''')
#     conn.commit()
#     conn.close()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/styles.css')
def serve_css():
    return send_from_directory('.', 'styles.css')

@app.route('/submit.css')
def serve_submit_css():
    return send_from_directory('.', 'submit.css')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    age = request.form.get('age')
    gender = request.form.get('gender')
    education = request.form.get('education')
    smoke = request.form.get('smoke')
    activity = request.form.get('activity')
    conditions = ','.join(request.form.getlist('conditions'))
    stress = request.form.get('stress')
    channels = ','.join(request.form.getlist('channels'))
    comments = request.form.get('comments')

    # Insert into database
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO responses (name, email, age, gender, education, smoke, activity, conditions, stress, channels, comments)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ''', (name, email, age, gender, education, smoke, activity, conditions, stress, channels, comments))
    conn.commit()
    conn.close()

    # Serve the thank you page
    return send_from_directory('.', 'submit.html')

if __name__ == '__main__':
    app.run(debug=True)