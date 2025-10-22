# 🎓 School Dashboard System

A comprehensive student and teacher dashboard system with interactive analytics and performance tracking.

## 📋 Overview

This system provides:
- **Student Dashboard**: Individual performance analytics, trends, and insights
- **Teacher Dashboard**: Class and subject-wise performance tracking
- **Login Portal**: Role-based access (Student, Teacher, Principal)
- **Interactive Charts**: Real-time data visualization with Chart.js
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- VS Code (recommended) or any code editor
- Web browser

### Installation & Setup

1. **Clone or Download** this folder to your local machine

2. **Open in VS Code**
   ```bash
   cd school_dashboard
   code .
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   python app_optimized.py
   ```

5. **Access the Dashboard**
   - Open your browser and go to: `http://localhost:5000`
   - The login portal will appear

## 🔐 Login Credentials

### Students
- **Username**: Any of these names: `Omar`, `Aarav`, `Fatima`, `Rohan`, `Leila`, `Kabir`, `Ananya`, `Yusuf`, `Ishita`, `Meera`, `Dev`, `Ritika`, `Nisha`, `Aditya`, `Sana`
- **Password**: `studentpass`
- **Role**: Select "Student"

### Teachers
- **Username**: Any of these names: `Rajesh`, `Ananya`, `Neha`, `Suresh`, `Kavita`, `Arvind`, `Priya`, `Imran`, `Shalini`, `Deepak`
- **Password**: `teacherpass`
- **Role**: Select "Teacher"

### Principal
- **Username**: `Maya`
- **Password**: `principalpass`
- **Role**: Select "Principal"

## 📁 Project Structure

```
school_dashboard/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── app_optimized.py                    # Main Flask application
├── teacher_utils.py                    # Teacher dashboard utilities
├── image.png                          # School logo
├── templates/                          # HTML templates
│   ├── login_portal.html              # Login page
│   ├── student_dashboard_template.html # Student dashboard
│   └── teacher_dashboard_template.html # Teacher dashboard
└── data/                              # Data files
    ├── Quality_Education_Master_15Students_Parametrized.xlsx
    ├── Updated- Quality Education Master Students Parametrized.xlsx
    └── processed/                     # Preprocessed data (auto-generated)
        ├── processed_student_data.json
        ├── processed_student_data.pkl
        ├── processed_teacher_data.json
        ├── processed_teacher_data.pkl
        ├── student_list.json
        ├── teacher_assignments.json
        └── processing_summary.json
```

## 🎯 Features

### Student Dashboard
- **KPI Tiles**: Overall proficiency, strengths, improvement areas
- **Interactive Charts**: Quarterly trends and subject-wise performance
- **Chapter Breakdowns**: Detailed performance by subject and chapter
- **Risk Analysis**: Identification of topics needing attention
- **Focus Areas**: Top focus topics and recently improved areas
- **Subject Narratives**: Performance summaries for each subject

### Teacher Dashboard
- **Class Overview**: Class proficiency, student count, at-risk students
- **Performance Metrics**: YoY delta, coverage percentage, grade comparison
- **Chapter Analytics**: Chapter-wise performance averages
- **Student Risk Grid**: Individual student topic risk analysis
- **Re-teach Suggestions**: Topics that need additional attention
- **Grouping Recommendations**: Suggested student groups for targeted support

## 🛠️ Technical Details

### Technology Stack
- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Charts**: Chart.js
- **Data Processing**: Pandas, NumPy
- **Data Storage**: JSON and Pickle files

### Performance Features
- **Preprocessed Data**: Fast loading with optimized data files
- **Responsive Design**: Mobile-friendly interface
- **Interactive Elements**: Dynamic charts and filtering
- **Real-time Updates**: Live data visualization

## 🔧 Customization

### Adding New Students
1. Update the Excel file in `data/` folder
2. Re-run data preprocessing (if needed)
3. Update the user credentials in `app_optimized.py`

### Modifying Dashboard Design
- Edit HTML templates in `templates/` folder
- Modify CSS styles for visual customization
- Add new chart types or features

### Extending Functionality
- Add new routes in `app_optimized.py`
- Create new templates in `templates/` folder
- Modify data processing logic in `teacher_utils.py`

## 🐛 Troubleshooting

### Common Issues

1. **"Port 5000 already in use"**
   - Solution: Change port in `app_optimized.py` or stop other applications
   - Alternative: Use `python app_optimized.py --port 5001`

2. **"Module not found" errors**
   - Solution: Ensure all dependencies are installed: `pip install -r requirements.txt`

3. **"Student not found" error**
   - Solution: Check if student name exists in the processed data files

4. **Dashboard not loading properly**
   - Solution: Check if all template files are in the `templates/` folder
   - Verify that processed data files exist in `data/processed/`

5. **Charts not displaying**
   - Solution: Check browser console for JavaScript errors
   - Ensure internet connection for Chart.js CDN

### Performance Issues
- **Slow Loading**: Ensure all processed data files are present
- **Memory Usage**: Check if pickle files are properly generated
- **Chart Rendering**: Verify Chart.js is loading correctly

## 📊 Sample Data

The system comes with sample data for 15 students across multiple subjects:
- **Subjects**: Mathematics, English, Science, Social Studies, Art
- **Assessment Types**: InClass, MonthlyTest, QuarterlyExam
- **Time Period**: Q1-Q4 quarterly data
- **Classes**: Multiple class sections (6, 7, 8)

## 🔮 Future Enhancements

- [ ] Real-time data updates
- [ ] Advanced analytics and ML insights
- [ ] Export functionality (PDF, Excel)
- [ ] Multi-language support
- [ ] Advanced user management
- [ ] API endpoints for mobile apps
- [ ] Integration with learning management systems

## 📞 Support

For support and questions:
- Check the troubleshooting section above
- Review the code comments in the Python files
- Ensure all dependencies are properly installed

## 📝 License

This project is open source and available for educational use.

---

**🎉 Enjoy using the School Dashboard System!**

**Happy Learning! 📚✨**
