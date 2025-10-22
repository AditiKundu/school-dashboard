# from _typeshed import NoneType
import pandas as pd
import json
import pickle
import os
import warnings
warnings.filterwarnings("ignore")

FILE_PATH = r"C:\Users\ADITI\OneDrive\Desktop\freelance-school-dashboard-feat-demo-paren-dashboard\Aditi_try\optimized_dashboard\data\Updated- Quality Education Master Students Parametrized.xlsx"
RISK_THRESHOLD = 2
DURATION_THRESHOLD_WEEKS = 36
WEEKS_PER_MONTH = 4

# Global variables to store preprocessed data
processed_teacher_data = None
teacher_assignments = None

def load_processed_teacher_data():
    """Load preprocessed teacher data from pickle file."""
    global processed_teacher_data, teacher_assignments
    
    try:
        # Get the directory of this file
        base_dir = os.path.dirname(__file__)
        data_dir = os.path.join(base_dir, "data", "processed")
        
        # Load processed teacher data
        pickle_file = os.path.join(data_dir, "processed_teacher_data.pkl")
        if os.path.exists(pickle_file):
            with open(pickle_file, 'rb') as f:
                processed_teacher_data = pickle.load(f)
            print(f"Loaded processed teacher data for {len(processed_teacher_data)} teachers")
        else:
            print(f"Processed teacher data file not found: {pickle_file}")
            return False
        
        # Load teacher assignments
        assignments_file = os.path.join(data_dir, "teacher_assignments.json")
        if os.path.exists(assignments_file):
            with open(assignments_file, 'r', encoding='utf-8') as f:
                assignments_data = json.load(f)
                teacher_assignments = assignments_data
            print("Loaded teacher assignments")
        else:
            print(f"Teacher assignments file not found: {assignments_file}")
            return False
            
        return True
    except Exception as e:
        print(f"Error loading processed teacher data: {str(e)}")
        return False

# Months and quarters
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

QUARTERS = {
    "Q1": ["Jan", "Feb", "Mar"],
    "Q2": ["Apr", "May", "Jun"],
    "Q3": ["Jul", "Aug", "Sep"],
    "Q4": ["Oct", "Nov", "Dec"]
}

def load_data(file_path: str) -> pd.DataFrame:
    """Load Excel data."""
    df = pd.read_excel(file_path, sheet_name='Master')
    return df

def get_score_columns(df: pd.DataFrame) -> list:
    """Identify score columns containing '-'."""
    return [col for col in df.columns if '-' in col]

def compute_overall_proficiency(df: pd.DataFrame, score_columns: list) -> pd.DataFrame:
    """Compute overall proficiency per student."""
    df['Overall Proficiency'] = df[score_columns].mean(axis=1, skipna=True)
    student_proficiency = df.groupby('Student Name')['Overall Proficiency'].mean().reset_index()
    return student_proficiency

def compute_quarters(row: pd.Series, score_columns: list) -> pd.Series:
    """Compute average per quarter for a row."""
    quarter_avgs = {}
    for q, months in QUARTERS.items():
        q_cols = [col for col in score_columns if col.split(" - ")[0] in months]
        quarter_avgs[q] = row[q_cols].mean(skipna=True)
    return pd.Series(quarter_avgs)

def month_columns(month: str, include_quarterly: bool = True) -> list:
    """Return score columns for a month."""
    cols = [f"{month} - InClass", f"{month} - MonthlyTest"]
    if include_quarterly:
        cols.append(f"{month} - QuarterlyExam")
    return cols

def calculate_risk(row: pd.Series) -> int:
    """Calculate risk duration in weeks per topic."""
    risk_weeks = 0
    for month in MONTHS:
        cols = month_columns(month)
        month_scores = row[cols].dropna()
        if any(month_scores <= RISK_THRESHOLD):
            risk_weeks += WEEKS_PER_MONTH
    return risk_weeks
# ==========================
# Teacher Name Mapping Functions
# ==========================

def get_teacher_name_mapping():
    """Create mapping from username to full teacher name."""
    df = load_data(FILE_PATH)
    unique_teachers = df['Teacher Name'].unique()
    
    # Create mapping based on first name matching
    name_mapping = {}
    for full_name in unique_teachers:
        # Extract first name from full name (e.g., "Mr. Rajesh Kumar" -> "Rajesh")
        first_name = full_name.split()[1] if len(full_name.split()) > 1 else full_name
        name_mapping[first_name] = full_name
    
    return name_mapping

def get_teacher_full_name(username):
    """Get full teacher name from username."""
    name_mapping = get_teacher_name_mapping()
    return name_mapping.get(username, username)

# ==========================
# Teacher Assignment Functions
# ==========================

def get_student_class_mapping():
    """Get student-class mapping from Excel data."""
    df = load_data(FILE_PATH)
    
    # Get unique student-class pairs
    student_class_df = df[['Student Name', 'Class']].drop_duplicates()
    
    # Create mapping by class
    students_by_class = {}
    for _, row in student_class_df.iterrows():
        class_num = row['Class']
        student_name = row['Student Name']
        if class_num not in students_by_class:
            students_by_class[class_num] = []
        students_by_class[class_num].append(student_name)
    
    return students_by_class

def get_teacher_assignments():
    """Get teacher assignments from Excel data."""
    df = load_data(FILE_PATH)
    
    # Get unique teacher-subject-class combinations
    teacher_df = df[['Teacher Name', 'Subject', 'Class']].drop_duplicates()
    
    # Create subject teacher assignments
    subject_teacher_assignments = {}
    for _, row in teacher_df.iterrows():
        teacher = row['Teacher Name']
        subject = row['Subject']
        class_num = row['Class']
        
        if teacher not in subject_teacher_assignments:
            subject_teacher_assignments[teacher] = {'subject': subject, 'classes': []}
        
        if class_num not in subject_teacher_assignments[teacher]['classes']:
            subject_teacher_assignments[teacher]['classes'].append(class_num)
    
    # Sort classes for each teacher
    for teacher in subject_teacher_assignments:
        subject_teacher_assignments[teacher]['classes'].sort()
    

    class_teacher_assignments = {
    "Coach Sarah Miller": 8,
    "Ms. Emily Carter": 6,
    "Mr. Suresh Menon": None,
    "Ms. Shalini Gupta": None,
    "Ms. Kavita Joshi": None,
    "Mr. Deepak Malhotra": None,
    "Mr. Rajesh Kumar": 7,
    "Mr. Arvind Iyer": None,
    "Mr. James Thompson": None,
    "Ms. Ananya Sharma": None,
    "Ms. Priya Nair":None,
    "Ms. Neha Verma": None,
    "Mr. Imran Khan": None
    }

    # # For class teacher assignments, we'll assume the teacher who teaches the most subjects in a class is the class teacher
    # # Or we can define this logic based on business rules
    # class_teacher_assignments = {}

    
    # # Count subjects taught by each teacher in each class
    # teacher_class_count = {}
    # for _, row in teacher_df.iterrows():
    #     teacher = row['Teacher Name']
    #     class_num = row['Class']
    #     key = (teacher, class_num)
    #     teacher_class_count[key] = teacher_class_count.get(key, 0) + 1
    
    # # Find the teacher with most subjects in each class (or first alphabetically if tie)
    # class_teachers = {}
    # for (teacher, class_num), count in teacher_class_count.items():
    #     if class_num not in class_teachers or count > class_teachers[class_num][1]:
    #         class_teachers[class_num] = (teacher, count)
    #     elif count == class_teachers[class_num][1] and teacher < class_teachers[class_num][0]:
    #         class_teachers[class_num] = (teacher, count)
    
    # # Create class teacher assignments
    # for class_num, (teacher, _) in class_teachers.items():
    #     class_teacher_assignments[teacher] = class_num
    
    # # Set None for teachers who are not class teachers
    # for teacher in subject_teacher_assignments:
    #     if teacher not in class_teacher_assignments:
    #         class_teacher_assignments[teacher] = None
    
    return class_teacher_assignments, subject_teacher_assignments

# ==========================
# Class Teacher Dashboard Functions
# ==========================

def get_class_teacher_data(teacher_name, class_teacher_assignments):
    """Generate class teacher dashboard data - showing all students in the teacher's assigned class."""
    try:
        # Convert username to full name for lookup
        full_teacher_name = get_teacher_full_name(teacher_name)
        
        # Check if teacher is a class teacher
        assigned_class = class_teacher_assignments.get(full_teacher_name)
        if assigned_class is None:
            return None
            
        # Load Excel data
        df = load_data(FILE_PATH)
        
        # Filter for the teacher's class directly from Excel data
        class_df = df[df['Class'] == assigned_class]
        
        if class_df.empty:
            return None
            
        score_columns = get_score_columns(class_df)
        
        # Get overall proficiency for each student
        student_proficiency = compute_overall_proficiency(class_df, score_columns)
        student_proficiency['Overall Proficiency %'] = (student_proficiency['Overall Proficiency'] * 20).round(1)
        
        # Get quarterly trends for each student
        quarterly_data = class_df.apply(lambda row: compute_quarters(row, score_columns), axis=1)
        quarterly_data["Student Name"] = class_df["Student Name"]
        student_quarters = quarterly_data.groupby("Student Name").mean().reset_index()
        
        # Merge proficiency and quarterly data
        class_overview = student_proficiency.merge(student_quarters, on='Student Name')
        
        # Calculate class statistics
        class_avg_proficiency = student_proficiency['Overall Proficiency %'].mean()
        total_students = len(student_proficiency)  # Use actual count from Excel data
        at_risk_students = len(student_proficiency[student_proficiency['Overall Proficiency %'] < 60])
        
        # Get subject-wise performance for the class
        subject_performance = []
        for subject in class_df['Subject'].unique():
            subject_df = class_df[class_df['Subject'] == subject]
            subject_proficiency = compute_overall_proficiency(subject_df, score_columns)
            avg_proficiency = (subject_proficiency['Overall Proficiency'].mean() * 20).round(1)
            subject_performance.append({
                'subject': subject,
                'avg_proficiency': avg_proficiency
            })
        
        return {
            'assigned_class': assigned_class,
            'total_students': total_students,
            'class_avg_proficiency': round(class_avg_proficiency, 1),
            'at_risk_students': at_risk_students,
            'student_overview': class_overview.to_dict('records'),
            'subject_performance': subject_performance
        }
        
    except Exception as e:
        print(f"Error generating class teacher data for {teacher_name}: {str(e)}")
        return None

# ==========================
# Subject Teacher Dashboard Functions
# ==========================

def get_subject_teacher_data(teacher_name, subject_teacher_assignments):
    """Generate subject teacher dashboard data - showing performance across multiple classes for the teacher's subject."""
    try:
        # Convert username to full name for lookup
        full_teacher_name = get_teacher_full_name(teacher_name)
        
        # Get subject teacher assignment
        assignment = subject_teacher_assignments.get(full_teacher_name)
        if assignment is None:
            return None
            
        subject = assignment['subject']
        classes = assignment['classes']
        
        # Load Excel data
        df = load_data(FILE_PATH)
        
        # Filter for the teacher's subject
        subject_df = df[df['Subject'] == subject]
        
        if subject_df.empty:
            return None
            
        score_columns = get_score_columns(subject_df)
        
        # Get class-wise performance
        class_performance = []
        for class_num in classes:
            # Filter by class directly from the Excel data
            class_subject_df = subject_df[subject_df['Class'] == class_num]
            
            if not class_subject_df.empty:
                # Calculate class proficiency for this subject
                class_proficiency = compute_overall_proficiency(class_subject_df, score_columns)
                avg_proficiency = (class_proficiency['Overall Proficiency'].mean() * 20).round(1)
                
                # Get quarterly data
                quarterly_data = class_subject_df.apply(lambda row: compute_quarters(row, score_columns), axis=1)
                q4_avg = quarterly_data['Q4'].mean() * 20  # Convert to percentage
                q3_avg = quarterly_data['Q3'].mean() * 20
                trend = "↑" if q4_avg > q3_avg else "↓" if q4_avg < q3_avg else "→"
                
                # Get student count
                student_count = len(class_proficiency)
                
                # At-risk students in this class for this subject
                at_risk_count = len(class_proficiency[class_proficiency['Overall Proficiency'] * 20 < 60])
                
                class_performance.append({
                    'class': class_num,
                    'student_count': student_count,
                    'avg_proficiency': avg_proficiency,
                    'q4_performance': round(q4_avg, 1),
                    'trend': trend,
                    'at_risk_count': at_risk_count,
                    'students': class_proficiency.to_dict('records')
                })
        
        # Overall subject statistics
        overall_proficiency = compute_overall_proficiency(subject_df, score_columns)
        overall_avg = (overall_proficiency['Overall Proficiency'].mean() * 20).round(1)
        total_students = len(overall_proficiency)
        total_at_risk = len(overall_proficiency[overall_proficiency['Overall Proficiency'] * 20 < 60])
        
        return {
            'subject': subject,
            'classes': classes,
            'overall_avg_proficiency': overall_avg,
            'total_students': total_students,
            'total_at_risk': total_at_risk,
            'class_performance': class_performance
        }
        
    except Exception as e:
        print(f"Error generating subject teacher data for {teacher_name}: {str(e)}")
        return None

# ==========================
# Teacher Dashboard Data Functions
# ==========================

def get_teacher_dashboard_data(teacher_name: str, subject_class: str = None) -> dict:
    """
    Returns all processed results for teacher dashboard including:
    - Class proficiency %
    - YoY Delta (Year over Year change)
    - At-risk students count
    - Coverage %
    - Class performance vs grade average
    - Chapter averages
    - Student x topics risk grid
    - Re-teach topics suggestions
    - Suggested groups
    """
    df = load_data(FILE_PATH)
    
    # Convert username to full name for filtering
    full_teacher_name = get_teacher_full_name(teacher_name)
    
    # Filter data by teacher name
    df = df[df['Teacher Name'] == full_teacher_name]
    
    if df.empty:
        # Return default values if no data found for teacher
        return {
            "class_proficiency": 0.0,
            "yoy_delta": 0.0,
            "at_risk_count": 0,
            "coverage_percent": 0.0,
            "performance_vs_grade": "No data available",
            "chapter_averages": pd.DataFrame(),
            "student_topic_risk": pd.DataFrame(),
            "reteach_topics": pd.DataFrame(),
            "suggested_groups": [],
            "total_students": 0
        }
    
    score_columns = get_score_columns(df)
    
    # Calculate class proficiency %
    class_proficiency = compute_overall_proficiency(df, score_columns)
    class_avg_proficiency = class_proficiency['Overall Proficiency'].mean() * 20  # Convert to percentage
    
    # Calculate YoY Delta (simulated as Q1 to Q4 change)
    quarterly_data = df.apply(lambda row: compute_quarters(row, score_columns), axis=1)
    quarterly_data["Student Name"] = df["Student Name"]
    student_quarters = quarterly_data.groupby("Student Name").mean().reset_index()
    q1_avg = student_quarters["Q1"].mean()
    q4_avg = student_quarters["Q4"].mean()
    yoy_delta = (q4_avg - q1_avg) * 20  # Convert to percentage change
    
    # Calculate at-risk students (students with overall proficiency < 60%)
    at_risk_students = class_proficiency[class_proficiency['Overall Proficiency'] * 20 < 60]
    at_risk_count = len(at_risk_students)
    
    # Calculate coverage % (simulated as completion rate of assessments)
    # Count non-null values across all score columns
    total_possible_scores = len(df) * len(score_columns)
    actual_scores = df[score_columns].count().sum()
    coverage_percent = (actual_scores / total_possible_scores) * 100
    
    # Class performance vs grade average (using overall class as grade)
    grade_average = class_avg_proficiency  # For now, same as class average
    performance_vs_grade =  "Consistent" #"On par with grade average"
    if class_avg_proficiency > grade_average + 2:
        performance_vs_grade = "Excelling" #"Above grade average"
    elif class_avg_proficiency < grade_average - 2:
        performance_vs_grade = "Needs Attention" #"Below grade average"
    
    # Chapter averages
    df_with_quarters = df.copy()
    quarter_scores = df_with_quarters.apply(lambda row: compute_quarters(row, score_columns), axis=1)
    quarter_scores["Subject"] = df_with_quarters["Subject"]
    quarter_scores["Chapter"] = df_with_quarters["Chapter"]
    chapter_quarters = quarter_scores.groupby(["Subject", "Chapter"]).mean().reset_index()
    chapter_quarters["Q4 %"] = chapter_quarters["Q4"] * 20
    chapter_quarters["Change %"] = (chapter_quarters["Q4"] - chapter_quarters["Q3"]) * 20
    
    # Student x Topics Risk Grid
    df["Risk Duration (weeks)"] = df.apply(calculate_risk, axis=1)
    student_topic_risk = df[df["Risk Duration (weeks)"] >= DURATION_THRESHOLD_WEEKS][
        ["Student Name", "Subject", "Chapter", "Topic", "Risk Duration (weeks)", "Class"]
    ].copy()
    
    # Create support level categories
    def categorize_risk(weeks):
        if weeks >= 48:
            return "Need Support"
        else:
            return "Needs Practice"
    
    student_topic_risk["Support Level"] = student_topic_risk["Risk Duration (weeks)"].apply(categorize_risk)
    
    # Aggregate by student-class-topic to remove duplicates and get maximum risk
    student_topic_risk_aggregated = student_topic_risk.groupby(['Student Name', 'Class', 'Subject', 'Topic']).agg({
        'Risk Duration (weeks)': 'max'  # Take the maximum risk duration
    }).reset_index()
    
    # Recalculate support level based on maximum duration
    student_topic_risk_aggregated['Support Level'] = student_topic_risk_aggregated['Risk Duration (weeks)'].apply(categorize_risk)
    
    # Replace the original with aggregated data
    student_topic_risk = student_topic_risk_aggregated
    
    # Re-teach Topics (topics with highest risk duration across multiple students)
    topic_risk_summary = student_topic_risk.groupby(["Subject", "Topic"]).agg({
        "Risk Duration (weeks)": ["mean", "count"],
        "Student Name": "count"
    }).reset_index()
    topic_risk_summary.columns = ["Subject", "Topic", "Avg_Risk_Duration", "Risk_Count", "Student_Count"]
    topic_risk_summary["Priority_Score"] = (
        topic_risk_summary["Avg_Risk_Duration"] * topic_risk_summary["Student_Count"]
    )
    reteach_topics = topic_risk_summary.nlargest(5, "Priority_Score")
    
    # Suggested Groups (group students by similar risk patterns)
    # Group students with similar subjects at risk
    student_subjects_at_risk = student_topic_risk.groupby("Student Name")["Subject"].apply(
        lambda x: list(set(x))
    ).reset_index()
    
    # Create groups based on common struggling subjects
    suggested_groups = []
    subjects_seen = set()
    
    for _, row in student_subjects_at_risk.iterrows():
        student = row["Student Name"]
        subjects = row["Subject"]
        
        # Find if there's a group for these subjects
        group_found = False
        for group in suggested_groups:
            if any(subj in group["subjects"] for subj in subjects):
                group["students"].append(student)
                group["subjects"] = list(set(group["subjects"] + subjects))
                group_found = True
                break
        
        if not group_found and len(subjects) > 0:
            suggested_groups.append({
                "group_name": f"Group {len(suggested_groups) + 1}",
                "students": [student],
                "subjects": subjects,
                "focus_area": subjects[0] if subjects else "General"
            })
    
    # Limit to top 3 groups by size
    suggested_groups = sorted(suggested_groups, key=lambda x: len(x["students"]), reverse=True)[:3]
    
    return {
        "class_proficiency": round(class_avg_proficiency, 1),
        "yoy_delta": round(yoy_delta, 1),
        "at_risk_count": at_risk_count,
        "coverage_percent": round(coverage_percent, 1),
        "performance_vs_grade": performance_vs_grade,
        "chapter_averages": chapter_quarters,
        "student_topic_risk": student_topic_risk,
        "reteach_topics": reteach_topics,
        "suggested_groups": suggested_groups,
        "total_students": len(df["Student Name"].unique())
    }

def generate_teacher_dashboard_data(teacher_name):
    """Generate dashboard data for a teacher using preprocessed data."""
    global processed_teacher_data, teacher_assignments
    
    if processed_teacher_data is None:
        print("Processed teacher data not loaded")
        return None
    
    try:
        # Get full teacher name from username
        full_teacher_name = get_teacher_full_name(teacher_name)
        
        if full_teacher_name not in processed_teacher_data:
            print(f"Teacher {full_teacher_name} not found in processed data")
            return None
        
        # Get preprocessed data for the teacher
        teacher_data = processed_teacher_data[full_teacher_name]
        
        # Get dashboard metrics
        metrics = teacher_data['dashboard_metrics']
        
        # Convert chapter averages to JSON
        chapter_averages_json = json.dumps(teacher_data['chapter_averages'])
        
        # Convert student topic risk to JSON
        student_topic_risk_json = json.dumps(teacher_data['student_topic_risk'])
        
        # Convert re-teach topics to JSON
        reteach_topics_json = json.dumps(teacher_data['reteach_topics'])
        
        # Convert suggested groups to JSON
        suggested_groups_json = json.dumps(teacher_data['suggested_groups'])
        
        # Get teacher assignment information
        teacher_assignment = teacher_assignments.get(full_teacher_name, {})
        
        # Determine grade and subject information
        grade = "N/A"
        subject = "N/A"
        role = "Teacher"
        assigned_class_number = "N/A"
        
        if teacher_data['is_class_teacher'] and teacher_data['class_teacher_data']:
            grade = teacher_data['class_teacher_data'].get('grade', 'N/A')
            role = "Class Teacher"
            # Get assigned class number from teacher assignments
            assigned_class_number = str(teacher_assignments.get('class_teacher_assignments', {}).get(full_teacher_name, 'N/A'))
        elif teacher_data['is_subject_teacher'] and teacher_data['subject_teacher_data']:
            subject = teacher_data['subject_teacher_data'].get('subject', 'N/A')
            role = "Subject Teacher"
        
        # If teacher has both roles, show both
        if teacher_data['is_class_teacher'] and teacher_data['is_subject_teacher']:
            role = "Class & Subject Teacher"
            if teacher_data['subject_teacher_data']:
                subject = teacher_data['subject_teacher_data'].get('subject', 'N/A')
            # Get assigned class number from teacher assignments
            assigned_class_number = str(teacher_assignments.get('class_teacher_assignments', {}).get(full_teacher_name, 'N/A'))

        return {
            'class_proficiency': str(metrics['class_proficiency']),
            'yoy_delta': str(metrics['yoy_delta']),
            'at_risk_count': str(metrics['at_risk_count']),
            'coverage_percent': str(metrics['coverage_percent']),
            'performance_vs_grade': metrics['performance_vs_grade'],
            'chapter_averages_json': chapter_averages_json,
            'student_topic_risk_json': student_topic_risk_json,
            'reteach_topics_json': reteach_topics_json,
            'suggested_groups_json': suggested_groups_json,
            # New data for class and subject teacher roles
            'class_teacher_data': teacher_data['class_teacher_data'],
            'subject_teacher_data': teacher_data['subject_teacher_data'],
            'is_class_teacher': teacher_data['is_class_teacher'],
            'is_subject_teacher': teacher_data['is_subject_teacher'],
            'class_teacher_data_json': json.dumps(teacher_data['class_teacher_data']) if teacher_data['class_teacher_data'] else "null",
            'subject_teacher_data_json': json.dumps(teacher_data['subject_teacher_data']) if teacher_data['subject_teacher_data'] else "null",
            # Header information
            'grade': grade,
            'subject': subject,
            'role': role,
            'assignedClassNumber': assigned_class_number
        }
    except Exception as e:
        print(f"Error generating teacher dashboard for {teacher_name}: {str(e)}")
        return None

