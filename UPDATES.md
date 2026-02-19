# 🎉 SkillSage Updates - JSON & CSV Support

## Latest Updates (December 7, 2025)

### ✅ JSON & CSV File Upload Support

The project has been enhanced to support both **JSON** and **CSV** file formats for course data input!

---

## 📋 What Changed

### 1. Dashboard Updates (`frontend/dashboard.py`)
- ✅ File uploader now accepts both CSV and JSON
- ✅ Auto-detection of file format
- ✅ Better error handling with user-friendly messages
- ✅ File info display (number of records, columns)

### 2. API Enhancements (`src/app.py`)
Added three new endpoints:
- ✅ `POST /upload-csv/` - Upload CSV files
- ✅ `POST /upload-json/` - Upload JSON files  
- ✅ `POST /upload-data/` - Auto-detect and upload

### 3. Documentation
- ✅ **DATA_FORMATS.md** - Complete format guide
- ✅ **JSON_CSV_SUPPORT.md** - Feature overview
- ✅ **UPDATES.md** - This file

### 4. Sample Data
- ✅ **data/sample_courses.json** - 5 sample courses in JSON format

---

## 🚀 How to Use

### Dashboard - Upload JSON/CSV

1. **Start Dashboard**
   ```bash
   streamlit run frontend/dashboard.py
   ```

2. **Upload File**
   - Sidebar → "1. Load Data"
   - Select "Upload File"
   - Choose CSV or JSON file
   - System auto-detects format

3. **Initialize Models**
   - Click "Initialize Embedder & Optimizer"
   - Models process your data

4. **Generate Paths**
   - Go to "Path Generator" tab
   - Enter skills and target role
   - Get personalized learning path!

### API - Upload Files

```bash
# Start API server
python -m uvicorn src.app:app --reload

# Upload CSV
curl -X POST http://localhost:8000/upload-csv/ \
  -F "file=@courses.csv"

# Upload JSON
curl -X POST http://localhost:8000/upload-json/ \
  -F "file=@courses.json"

# Auto-detect format
curl -X POST http://localhost:8000/upload-data/ \
  -F "file=@courses.csv"
```

---

## 📊 Supported Formats

### CSV Format
```csv
course_id,title,description,platform,rating,reviews,duration_weeks,level,skills
course_001,Python Basics,Learn Python,Coursera,4.8,2500,6,Beginner,Python
```

### JSON Format
```json
[
  {
    "course_id": "course_001",
    "title": "Python Basics",
    "platform": "Coursera",
    "rating": 4.8,
    "level": "Beginner",
    "skills": ["Python"]
  }
]
```

---

## 🎯 Key Features

✅ **Flexible Input** - Accept both CSV and JSON  
✅ **Auto-Detection** - Automatically detect file format  
✅ **Easy Upload** - Drag-and-drop in dashboard  
✅ **API Support** - Programmatic file upload  
✅ **Error Handling** - Clear error messages  
✅ **Data Preview** - See sample data in responses  
✅ **Validation** - Automatic data validation  

---

## 📁 Files Modified/Created

### Modified Files
- `frontend/dashboard.py` - File upload UI
- `src/app.py` - New API endpoints

### New Files
- `DATA_FORMATS.md` - Format specifications
- `JSON_CSV_SUPPORT.md` - Feature guide
- `UPDATES.md` - This file
- `data/sample_courses.json` - Sample data

### Unchanged
- `src/data_loader.py` - Already supported both formats
- All other core modules

---

## 🧪 Testing

### Test CSV Upload
```bash
# Create test CSV
echo "course_id,title,platform,rating,level,skills" > test.csv
echo "c1,Python,Coursera,4.8,Beginner,Python" >> test.csv

# Upload via dashboard or API
curl -X POST http://localhost:8000/upload-csv/ \
  -F "file=@test.csv"
```

### Test JSON Upload
```bash
# Create test JSON
cat > test.json << EOF
[
  {
    "course_id": "c1",
    "title": "Python",
    "platform": "Coursera",
    "rating": 4.8,
    "level": "Beginner",
    "skills": ["Python"]
  }
]
EOF

# Upload via dashboard or API
curl -X POST http://localhost:8000/upload-json/ \
  -F "file=@test.json"
```

---

## 📚 Documentation

### New Documentation
- **DATA_FORMATS.md** - Complete guide for CSV/JSON formats
- **JSON_CSV_SUPPORT.md** - Feature overview and examples
- **UPDATES.md** - This changelog

### View Documentation
```bash
# In project directory
cat DATA_FORMATS.md
cat JSON_CSV_SUPPORT.md
```

---

## 🔄 Data Flow

```
CSV/JSON File
    ↓
Upload (Dashboard or API)
    ↓
Format Detection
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
Ready for Recommendations!
```

---

## 💡 Example Workflows

### Workflow 1: Dashboard with JSON
```bash
1. streamlit run frontend/dashboard.py
2. Sidebar → Upload File
3. Select sample_courses.json
4. Click "Initialize Embedder & Optimizer"
5. Go to Path Generator
6. Enter skills and target role
7. Get personalized learning path!
```

### Workflow 2: API with CSV
```bash
1. python -m uvicorn src.app:app --reload
2. curl -X POST http://localhost:8000/upload-csv/ \
     -F "file=@courses.csv"
3. Use returned data in your application
```

### Workflow 3: Programmatic Loading
```python
from src.data_loader import CourseDataLoader

loader = CourseDataLoader()
courses = loader.load_course_data("courses.json")
# or
courses = loader.load_course_data("courses.csv")

courses_clean = loader.preprocess_courses()
print(f"Loaded {len(courses_clean)} courses")
```

---

## 🎓 Sample Data

### Using Sample JSON
```bash
# Sample file is at: data/sample_courses.json
# Contains 5 courses:
# - Python for Data Science
# - Machine Learning Fundamentals
# - Deep Learning with TensorFlow
# - Web Development with React
# - Cloud Computing with AWS

# Upload in dashboard:
# 1. Sidebar → Upload File
# 2. Select data/sample_courses.json
# 3. Initialize models
# 4. Generate paths!
```

---

## ✨ Benefits

### For Users
- 📊 Use your preferred format (CSV or JSON)
- 🚀 Quick data upload and processing
- 🎯 Automatic format detection
- 📈 Better data organization

### For Developers
- 🔌 REST API for programmatic access
- 📝 Clear API documentation
- 🧪 Easy to test and integrate
- 🛠️ Flexible data handling

---

## 🔗 Related Resources

- **README.md** - Project overview
- **QUICKSTART.md** - Quick start guide
- **SETUP.md** - Installation guide
- **ARCHITECTURE.md** - System design
- **DATA_FORMATS.md** - Format specifications
- **JSON_CSV_SUPPORT.md** - Feature guide

---

## 📞 Support

### Common Questions

**Q: Can I use both CSV and JSON?**  
A: Yes! Use whichever format you prefer.

**Q: How do I know which format to use?**  
A: Both work equally well. CSV is simpler for spreadsheets, JSON is better for nested data.

**Q: Can I convert between formats?**  
A: Yes! Load one format and save as another using pandas.

**Q: What if my file has errors?**  
A: The system will show a clear error message indicating what's wrong.

---

## 🚀 Next Steps

1. **Try the Sample Data**
   - Upload `data/sample_courses.json`
   - Generate a learning path
   - Explore the dashboard

2. **Use Your Own Data**
   - Prepare your course data in CSV or JSON
   - Upload via dashboard or API
   - Generate personalized paths

3. **Integrate with APIs**
   - Use REST endpoints
   - Build custom applications
   - Automate workflows

---

## 📊 Project Status

| Component | Status |
|-----------|--------|
| CSV Support | ✅ Complete |
| JSON Support | ✅ Complete |
| Dashboard Upload | ✅ Complete |
| API Endpoints | ✅ Complete |
| Documentation | ✅ Complete |
| Sample Data | ✅ Complete |
| Testing | ✅ Ready |

---

## 🎉 Summary

SkillSage now supports both **CSV** and **JSON** file formats for flexible data input! 

- 📊 Upload CSV files from spreadsheets
- 📄 Upload JSON files from APIs or databases
- 🚀 Auto-detection handles both formats
- 🎯 Same powerful recommendations either way

**Ready to use!** Start with the sample JSON file or upload your own data! 🚀

---

**Last Updated**: December 7, 2025  
**Status**: ✅ Complete and Ready for Use
