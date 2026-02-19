# SkillSage Data Formats Guide

## Supported File Formats

SkillSage now supports both **CSV** and **JSON** formats for course data input.

---

## 📋 CSV Format

### File Structure
```csv
course_id,title,description,platform,rating,reviews,duration_weeks,level,skills,price
course_001,Python for Data Science,Learn Python programming,Coursera,4.8,2500,6,Beginner,"Python, Data Analysis",49.99
course_002,Machine Learning 101,Intro to ML,Udemy,4.6,1800,8,Intermediate,"ML, Python",79.99
```

### Required Columns
- `course_id` - Unique identifier for the course
- `title` - Course title
- `description` - Course description
- `platform` - Platform name (Coursera, Udemy, edX, etc.)
- `rating` - Course rating (0-5)
- `reviews` - Number of reviews
- `duration_weeks` - Duration in weeks
- `level` - Difficulty level (Beginner, Intermediate, Advanced)
- `skills` - Comma-separated list of skills

### Optional Columns
- `price` - Course price
- `instructor` - Instructor name
- `language` - Course language
- `certification` - Whether course offers certification

### Example CSV
```csv
course_id,title,description,platform,rating,reviews,duration_weeks,level,skills
course_001,Python Basics,Learn Python fundamentals,Coursera,4.8,2500,6,Beginner,Python
course_002,Data Analysis,Advanced data analysis techniques,Udemy,4.6,1800,8,Intermediate,"Python, Pandas, Data Analysis"
course_003,ML Mastery,Deep dive into machine learning,edX,4.7,1200,10,Advanced,"Machine Learning, Python, scikit-learn"
```

---

## 📄 JSON Format

### File Structure
```json
[
  {
    "course_id": "course_001",
    "title": "Python for Data Science",
    "description": "Learn Python programming for data science",
    "platform": "Coursera",
    "rating": 4.8,
    "reviews": 2500,
    "duration_weeks": 6,
    "level": "Beginner",
    "skills": ["Python", "Data Analysis", "Pandas"],
    "price": 49.99
  },
  {
    "course_id": "course_002",
    "title": "Machine Learning Fundamentals",
    "description": "Introduction to machine learning",
    "platform": "Udemy",
    "rating": 4.6,
    "reviews": 1800,
    "duration_weeks": 8,
    "level": "Intermediate",
    "skills": ["Machine Learning", "Python", "scikit-learn"],
    "price": 79.99
  }
]
```

### JSON Schema
```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "course_id": {"type": "string"},
      "title": {"type": "string"},
      "description": {"type": "string"},
      "platform": {"type": "string"},
      "rating": {"type": "number", "minimum": 0, "maximum": 5},
      "reviews": {"type": "integer"},
      "duration_weeks": {"type": "integer"},
      "level": {"type": "string", "enum": ["Beginner", "Intermediate", "Advanced"]},
      "skills": {"type": "array", "items": {"type": "string"}},
      "price": {"type": "number"}
    },
    "required": ["course_id", "title", "platform", "rating", "level", "skills"]
  }
}
```

### Example JSON
```json
[
  {
    "course_id": "py_001",
    "title": "Python Programming",
    "description": "Complete Python course",
    "platform": "Coursera",
    "rating": 4.8,
    "reviews": 5000,
    "duration_weeks": 8,
    "level": "Beginner",
    "skills": ["Python", "Programming"],
    "price": 49.99
  },
  {
    "course_id": "ml_001",
    "title": "Machine Learning",
    "description": "ML fundamentals and applications",
    "platform": "Udemy",
    "rating": 4.6,
    "reviews": 3000,
    "duration_weeks": 10,
    "level": "Intermediate",
    "skills": ["Machine Learning", "Python", "Data Science"],
    "price": 79.99
  }
]
```

---

## 🎯 How to Use

### Dashboard Upload

1. **Open Dashboard**
   ```bash
   streamlit run frontend/dashboard.py
   ```

2. **Select Data Source**
   - Choose "Upload File" in sidebar
   - Click file uploader

3. **Select File**
   - Choose CSV or JSON file
   - File is automatically detected and processed

4. **Initialize Models**
   - Click "Initialize Embedder & Optimizer"
   - Models will process your data

### API Upload

#### Upload CSV
```bash
curl -X POST http://localhost:8000/upload-csv/ \
  -F "file=@courses.csv"
```

#### Upload JSON
```bash
curl -X POST http://localhost:8000/upload-json/ \
  -F "file=@courses.json"
```

#### Auto-Detect Format
```bash
curl -X POST http://localhost:8000/upload-data/ \
  -F "file=@courses.csv"
# or
curl -X POST http://localhost:8000/upload-data/ \
  -F "file=@courses.json"
```

### Python Code

```python
import pandas as pd
from src.data_loader import CourseDataLoader

loader = CourseDataLoader()

# Load CSV
courses_csv = loader.load_course_data("courses.csv")

# Load JSON
courses_json = loader.load_course_data("courses.json")

# Preprocess
courses_processed = loader.preprocess_courses()
```

---

## 📊 Data Validation

### Required Fields
- `course_id` - Must be unique
- `title` - Cannot be empty
- `platform` - Must be valid platform name
- `rating` - Must be between 0 and 5
- `level` - Must be Beginner, Intermediate, or Advanced
- `skills` - Must be non-empty list/array

### Optional Fields
- `description` - Course description
- `reviews` - Number of reviews (default: 0)
- `duration_weeks` - Course duration (default: 4)
- `price` - Course price (default: 0)

### Data Cleaning
The system automatically:
- Normalizes ratings to 0-5 scale
- Converts skill strings to lowercase
- Handles missing values
- Removes duplicates
- Validates data types

---

## 🔄 Data Flow

```
CSV/JSON File
    ↓
Upload (Dashboard or API)
    ↓
Parse & Validate
    ↓
Convert to DataFrame
    ↓
Preprocess & Clean
    ↓
Generate Embeddings
    ↓
Build Skill Graph
    ↓
Ready for Recommendations
```

---

## 📝 Sample Data Files

### Sample JSON
Located at: `data/sample_courses.json`

Contains 5 sample courses with all required fields.

### Sample CSV
Create your own with this template:

```csv
course_id,title,description,platform,rating,reviews,duration_weeks,level,skills
course_001,Course Title,Description here,Coursera,4.5,100,6,Beginner,Skill1
course_002,Another Course,More description,Udemy,4.7,200,8,Intermediate,Skill1; Skill2
```

---

## 🚀 API Endpoints

### POST /upload-csv/
Upload and process CSV file.

**Request:**
```bash
curl -X POST http://localhost:8000/upload-csv/ \
  -F "file=@courses.csv"
```

**Response:**
```json
{
  "status": "success",
  "message": "CSV file uploaded successfully",
  "records": 100,
  "columns": ["course_id", "title", "platform", ...],
  "data": [...]
}
```

### POST /upload-json/
Upload and process JSON file.

**Request:**
```bash
curl -X POST http://localhost:8000/upload-json/ \
  -F "file=@courses.json"
```

**Response:**
```json
{
  "status": "success",
  "message": "JSON file uploaded successfully",
  "records": 100,
  "columns": ["course_id", "title", "platform", ...],
  "data": [...]
}
```

### POST /upload-data/
Auto-detect and upload CSV or JSON.

**Request:**
```bash
curl -X POST http://localhost:8000/upload-data/ \
  -F "file=@courses.csv"
```

**Response:**
```json
{
  "status": "success",
  "message": "CSV file uploaded and processed successfully",
  "file_type": "CSV",
  "records": 100,
  "columns": [...],
  "sample_data": [...],
  "data_summary": {
    "total_rows": 100,
    "total_columns": 9,
    "column_types": {...}
  }
}
```

---

## ⚠️ Common Issues

### Issue: "Unsupported file format"
**Solution**: Use only CSV or JSON files. Check file extension.

### Issue: "Invalid JSON format"
**Solution**: Validate JSON using `jsonlint` or similar tool.

### Issue: "Missing required columns"
**Solution**: Ensure all required columns are present in your file.

### Issue: "Invalid rating values"
**Solution**: Ratings must be between 0 and 5.

### Issue: "Empty skills field"
**Solution**: Each course must have at least one skill.

---

## 💡 Best Practices

1. **Validate Data First**
   - Check for missing values
   - Verify data types
   - Ensure unique course IDs

2. **Use Consistent Format**
   - Keep skill names consistent
   - Use standard platform names
   - Maintain consistent rating scale

3. **Include Descriptions**
   - Detailed descriptions improve embeddings
   - Better recommendations with more context

4. **Organize Skills**
   - Use consistent skill naming
   - Avoid duplicates with different cases
   - Group related skills

5. **Test with Sample Data**
   - Start with small dataset
   - Verify results
   - Scale up gradually

---

## 📚 Example Workflows

### Workflow 1: Load CSV Data
```bash
# 1. Prepare CSV file with courses
# 2. Open dashboard
streamlit run frontend/dashboard.py

# 3. Upload CSV in sidebar
# 4. Initialize models
# 5. Generate learning paths
```

### Workflow 2: Load JSON Data
```bash
# 1. Prepare JSON file with courses
# 2. Start API server
python -m uvicorn src.app:app --reload

# 3. Upload via API
curl -X POST http://localhost:8000/upload-data/ \
  -F "file=@courses.json"

# 4. Use in dashboard or API
```

### Workflow 3: Programmatic Loading
```python
from src.data_loader import CourseDataLoader
import pandas as pd

# Load data
loader = CourseDataLoader()
courses = loader.load_course_data("courses.json")

# Preprocess
courses_clean = loader.preprocess_courses()

# Use in recommendations
print(f"Loaded {len(courses_clean)} courses")
```

---

## 🔗 Related Documentation

- **README.md** - Project overview
- **SETUP.md** - Installation guide
- **ARCHITECTURE.md** - System design
- **QUICKSTART.md** - Quick start guide

---

**Last Updated**: December 7, 2025  
**Status**: ✅ JSON and CSV support fully implemented
