from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import json
import pickle
import os
from datetime import datetime
from teacher_utils import (
    get_teacher_assignments,
    get_student_class_mapping,
    generate_teacher_dashboard_data,
    load_processed_teacher_data
)

app = Flask(__name__)

# Configuration
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
PROCESSED_DATA_FILE = os.path.join(DATA_DIR, 'processed_student_data.json')
STUDENT_LIST_FILE = os.path.join(DATA_DIR, 'student_list.json')

# Dummy users database with student details
users = {
    'Omar': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 10', 'entitlement_id': 'QES24001', 'class_teacher': 'Ms. Sarah Johnson'},
    'Aarav': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 9', 'entitlement_id': 'QES24002', 'class_teacher': 'Mr. David Chen'},
    'Fatima': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 11', 'entitlement_id': 'QES24003', 'class_teacher': 'Ms. Emily Rodriguez'},
    'Rohan': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 10', 'entitlement_id': 'QES24004', 'class_teacher': 'Mr. Michael Brown'},
    'Leila': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 9', 'entitlement_id': 'QES24005', 'class_teacher': 'Ms. Lisa Wang'},
    'Kabir': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 12', 'entitlement_id': 'QES24006', 'class_teacher': 'Mr. James Wilson'},
    'Ananya': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 11', 'entitlement_id': 'QES24007', 'class_teacher': 'Ms. Maria Garcia'},
    'Yusuf': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 10', 'entitlement_id': 'QES24008', 'class_teacher': 'Mr. Ahmed Hassan'},
    'Ishita': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 9', 'entitlement_id': 'QES24009', 'class_teacher': 'Ms. Priya Sharma'},
    'Meera': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 11', 'entitlement_id': 'QES24010', 'class_teacher': 'Mr. Raj Patel'},
    'Dev': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 10', 'entitlement_id': 'QES24011', 'class_teacher': 'Ms. Neha Singh'},
    'Ritika': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 12', 'entitlement_id': 'QES24012', 'class_teacher': 'Mr. Vikram Kumar'},
    'Nisha': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 9', 'entitlement_id': 'QES24013', 'class_teacher': 'Ms. Sunita Reddy'},
    'Aditya': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 11', 'entitlement_id': 'QES24014', 'class_teacher': 'Mr. Arjun Mehta'},
    'Sana': {'password': 'studentpass', 'role': 'student', 'grade': 'Grade 10', 'entitlement_id': 'QES24015', 'class_teacher': 'Ms. Kavya Nair'},

    'Rajesh': {'password': 'teacherpass', 'role': 'teacher'},
    'Ananya': {'password': 'teacherpass', 'role': 'teacher'},
    'Neha': {'password': 'teacherpass', 'role': 'teacher'},
    'Suresh': {'password': 'teacherpass', 'role': 'teacher'},
    'Kavita': {'password': 'teacherpass', 'role': 'teacher'},
    'Arvind': {'password': 'teacherpass', 'role': 'teacher'},
    'Priya': {'password': 'teacherpass', 'role': 'teacher'},
    'Imran': {'password': 'teacherpass', 'role': 'teacher'},
    'Shalini': {'password': 'teacherpass', 'role': 'teacher'},
    'Deepak': {'password': 'teacherpass', 'role': 'teacher'},

    'Maya': {'password': 'principalpass', 'role': 'principal'}
}

class_teacher_assignments, subject_teacher_assignments = get_teacher_assignments()
students_by_class = get_student_class_mapping()

# Global variable to store processed data
processed_data = None
student_list = None

def load_processed_data():
    """Load the preprocessed data from JSON file."""
    global processed_data, student_list
    
    try:
        # Load processed student data
        if os.path.exists(PROCESSED_DATA_FILE):
            with open(PROCESSED_DATA_FILE, 'r') as f:
                processed_data = json.load(f)
            print(f"Loaded processed data for {len(processed_data)} students")
        else:
            print(f"Processed data file not found: {PROCESSED_DATA_FILE}")
            print("Please run the data_preprocessing.ipynb notebook first!")
            return False
        
        # Load student list
        if os.path.exists(STUDENT_LIST_FILE):
            with open(STUDENT_LIST_FILE, 'r') as f:
                student_list = json.load(f)
            print(f"Loaded student list: {student_list}")
        else:
            print(f"Student list file not found: {STUDENT_LIST_FILE}")
            return False
        
        # Load processed teacher data
        if load_processed_teacher_data():
            print("Loaded processed teacher data")
        else:
            print("Failed to load processed teacher data")
            print("Please run the preprocess_teacher_data.py script first!")
            return False
            
        return True
    except Exception as e:
        print(f"Error loading processed data: {str(e)}")
        return False

def generate_student_dashboard_data(student_name):
    """Generate dashboard data for a specific student using preprocessed data."""
    global processed_data
    
    if processed_data is None:
        print("Processed data not loaded")
        return None
    
    if student_name not in processed_data:
        print(f"Student {student_name} not found in processed data")
        return None
    
    try:
        # Get preprocessed data for the student
        student_data = processed_data[student_name]
        
        # Calculate KPI values - show average grade instead of percentage
        overall_value = round(student_data["overall_proficiency"], 2)  # Keep as average grade (5-point scale)
        top_strength_value = student_data["top_strength"]
        top_gap_value = student_data["top_gap"]
        # Calculate recently improved subject
        recently_improved_topics = student_data["recently_improved"]
        if recently_improved_topics:
            # Get the first (most improved) topic and extract subject
            most_improved_topic = recently_improved_topics[0]
            recently_improved_subject = most_improved_topic.split(':')[0].strip()
        else:
            recently_improved_subject = "N/A"
        
        # Monthly trend data
        monthly_values = student_data["monthly_data"]
        monthly_json = json.dumps(monthly_values)
        
        # Subject-wise monthly data
        subject_monthly_data = student_data["subject_monthly_data"]
        subject_monthly_json = json.dumps(subject_monthly_data)
        
        # Chapter breakdowns
        chapter_breakdowns_dict = student_data["chapter_breakdowns"]
        chapter_breakdowns_json = json.dumps(chapter_breakdowns_dict)
        
        # Subject narratives HTML
        subject_narratives_html = "<ul class='subject-narratives-list'>"
        for narrative in student_data["subject_narratives"]:
            narrative_class = narrative['Narrative'].lower().replace(' ', '-')
            subject_narratives_html += f"<li><span class='subject-name'>{narrative['Subject']}</span><span class='narrative-status {narrative_class}'>{narrative['Narrative']}</span></li>"
        subject_narratives_html += "</ul>"
        
        # Focus topics HTML
        focus_topics_list = student_data["focus_topics"]
        focus_topics_html = "<div class='focus-topics-container'>"
        for topic in focus_topics_list:
            focus_topics_html += f"<div class='focus-topic-item'>{topic}</div>"
        focus_topics_html += "</div>"
        
        # Recently improved HTML
        recently_improved_topics = student_data["recently_improved"]
        recently_improved_html = "<div class='focus-topics-container'>"
        for topic in recently_improved_topics:
            recently_improved_html += f"<div class='focus-topic-item'>{topic}</div>"
        recently_improved_html += "</div>"
        
        # Risk topics JSON
        risk_topics_data = student_data["risk_topics"]
        risk_topics_json = json.dumps(risk_topics_data)
        
        return {
            'overall_proficiency': f"{overall_value}",
            'top_strength': str(top_strength_value),
            'top_gap': str(top_gap_value),
            'recently_improved_subject': recently_improved_subject,
            'monthly_data_json': monthly_json,
            'subject_monthly_json': subject_monthly_json,
            'chapter_breakdowns_json': chapter_breakdowns_json,
            'subject_narratives': subject_narratives_html,
            'focus_topics': focus_topics_html,
            'recently_improved': recently_improved_html,
            'risk_topics_json': risk_topics_json
        }
    except Exception as e:
        print(f"Error generating dashboard for {student_name}: {str(e)}")
        return None

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = ''
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']

        user = users.get(username)

        if user and user['password'] == password and user['role'] == role:
            if role == 'student':
                return redirect(url_for('student_dashboard', username=username))
            elif role == 'teacher':
                 return redirect(url_for('teacher_dashboard', username=username))
            elif role == 'principal':
                return f"<h1>Welcome, Principal {username}!</h1><p>Principal dashboard coming soon.</p>"
        else:
            error = 'Invalid credentials or role. Try again.'

    return render_template('login_portal.html', error=error)

@app.route('/student_dashboard')
def student_dashboard():
    username = request.args.get('username', 'Student')
    
    # Generate dashboard data using the optimized system
    dashboard_data = generate_student_dashboard_data(username)
    
    if dashboard_data is None:
        return f"<h1>Error</h1><p>Could not generate dashboard for {username}. Please check if the student data exists and the preprocessing has been completed.</p>"
    
    # Load the dashboard template
    try:
        template_path = os.path.join(os.path.dirname(__file__), "templates", "student_dashboard_template.html")
        with open(template_path, "r", encoding="utf-8") as f:
            html_template = f.read()
        
        # Get student details
        student_info = users.get(username, {})
        grade = student_info.get('grade', 'Grade 10')
        entitlement_id = student_info.get('entitlement_id', 'QES24000')
        class_teacher = student_info.get('class_teacher', 'Ms. Default Teacher')
        
        # Replace placeholders with actual data
        html_output = (
            html_template.replace("{{username}}", username)
                         .replace("{{grade}}", grade)
                         .replace("{{entitlement_id}}", entitlement_id)
                         .replace("{{class_teacher}}", class_teacher)
                         .replace("{{overall_proficiency}}", dashboard_data['overall_proficiency'])
                         .replace("{{top_strength}}", dashboard_data['top_strength'])
                         .replace("{{top_gap}}", dashboard_data['top_gap'])
                         .replace("{{recently_improved_subject}}", dashboard_data['recently_improved_subject'])
                         .replace("{{monthly_data_json}}", dashboard_data['monthly_data_json'])
                         .replace("{{subject_monthly_json}}", dashboard_data['subject_monthly_json'])
                         .replace("{{chapter_breakdowns_json}}", dashboard_data['chapter_breakdowns_json'])
                         .replace("{{subject_narratives}}", dashboard_data['subject_narratives'])
                         .replace("{{focus_topics}}", dashboard_data['focus_topics'])
                         .replace("{{recently_improved}}", dashboard_data['recently_improved'])
                         .replace("{{risk_topics_json}}", dashboard_data['risk_topics_json'])
        )
        
        return html_output
        
    except Exception as e:
        return f"<h1>Error</h1><p>Could not load dashboard template: {str(e)}</p>"

@app.route('/teacher_dashboard')
def teacher_dashboard():
    username = request.args.get('username', 'Teacher')
    
    # Generate dashboard data using the teacher system
    dashboard_data = generate_teacher_dashboard_data(username)
    
    if dashboard_data is None:
        return f"<h1>Error</h1><p>Could not generate teacher dashboard for {username}. Please check the data.</p>"
    
    # Load the dashboard template
    try:
        template_path = os.path.join(os.path.dirname(__file__), "templates", "teacher_dashboard_template.html")
        with open(template_path, "r", encoding="utf-8") as f:
            html_template = f.read()
        
        # Replace placeholders with actual data
        html_output = (
            html_template.replace("{{username}}", username)
                         .replace("{{grade}}", dashboard_data['grade'])
                         .replace("{{subject}}", dashboard_data['subject'])
                         .replace("{{role}}", dashboard_data['role'])
                         .replace("{{assignedClassNumber}}", dashboard_data['assignedClassNumber'])
                         .replace("{{class_proficiency}}", dashboard_data['class_proficiency'])
                         .replace("{{yoy_delta}}", dashboard_data['yoy_delta'])
                         .replace("{{at_risk_count}}", dashboard_data['at_risk_count'])
                         .replace("{{coverage_percent}}", dashboard_data['coverage_percent'])
                         .replace("{{performance_vs_grade}}", dashboard_data['performance_vs_grade'])
                         .replace("{{chapter_averages_json}}", dashboard_data['chapter_averages_json'])
                         .replace("{{student_topic_risk_json}}", dashboard_data['student_topic_risk_json'])
                         .replace("{{reteach_topics_json}}", dashboard_data['reteach_topics_json'])
                         .replace("{{suggested_groups_json}}", dashboard_data['suggested_groups_json'])
                         .replace("{{class_teacher_data_json}}", dashboard_data['class_teacher_data_json'])
                         .replace("{{subject_teacher_data_json}}", dashboard_data['subject_teacher_data_json'])
                         .replace("{{is_class_teacher|lower}}", str(dashboard_data['is_class_teacher']).lower())
                         .replace("{{is_subject_teacher|lower}}", str(dashboard_data['is_subject_teacher']).lower())
        )
        
        return html_output
        
    except Exception as e:
        return f"<h1>Error</h1><p>Could not load teacher dashboard template: {str(e)}</p>"

@app.route('/image.png')
def serve_logo():
    """Serve the logo image."""
    return send_from_directory(BASE_DIR, 'image.png')

@app.route('/status')
def status():
    """Status endpoint to check if the system is ready."""
    global processed_data, student_list
    
    status_info = {
        'processed_data_loaded': processed_data is not None,
        'student_list_loaded': student_list is not None,
        'total_students': len(student_list) if student_list else 0,
        'students': student_list if student_list else [],
        'data_file_exists': os.path.exists(PROCESSED_DATA_FILE),
        'student_list_file_exists': os.path.exists(STUDENT_LIST_FILE),
        'timestamp': datetime.now().isoformat()
    }
    
    return json.dumps(status_info, indent=2)

if __name__ == '__main__':
    print("Starting Optimized Dashboard Application...")
    
    # Load processed data on startup
    if load_processed_data():
        print("System ready! Starting Flask server...")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("System not ready. Please run data preprocessing first.")
        print("To fix this:")
        print("   1. Run the data_preprocessing.ipynb notebook")
        print("   2. Run the preprocess_teacher_data.py script")
        print("   3. Make sure the processed data files are created")
        print("   4. Restart this application")
