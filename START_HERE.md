# 🎓 SkillSage - START HERE

Welcome to SkillSage! This document will get you up and running in 5 minutes.

## ⚡ Quick Start (5 Minutes)

### Step 1: Install Dependencies (2 minutes)
```bash
cd C:\Users\jayas\CascadeProjects\skillsage
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Run the Dashboard (1 minute)
```bash
streamlit run frontend/dashboard.py
```

Your browser will open to `http://localhost:8501`

### Step 3: Explore (2 minutes)
1. Click "Generate Data" in the sidebar (100 courses, 50 learners)
2. Click "Initialize Embedder & Optimizer"
3. Go to "Path Generator" tab
4. Enter your skills and target role
5. Click "Generate Path"

**Done!** You now have a personalized learning path! 🎉

---

## 📚 What is SkillSage?

SkillSage is an **AI-powered learning path recommender** that:

✅ Analyzes your current skills  
✅ Understands your career goals  
✅ Recommends the optimal course sequence  
✅ Estimates time to reach your target role  
✅ Identifies skill gaps  
✅ Provides quality metrics for each path  

**Example Output:**
```
Goal: Become a Data Scientist
Current Skills: Python, Statistics
Recommended Path:
  1. Data Analysis (6 weeks) → Rating: 4.5/5
  2. Machine Learning (8 weeks) → Rating: 4.7/5
  3. Deep Learning (8 weeks) → Rating: 4.6/5
  
Total Time: 22 weeks
Skill Coverage: 100%
Path Quality: 85%
```

---

## 🎯 Main Features

### 📊 Dashboard
- **Overview Tab**: See dataset statistics
- **Path Generator**: Create personalized learning paths
- **Recommendations**: Get course suggestions
- **Analytics**: Explore trends and insights

### 🔌 REST API
- Generate learning paths programmatically
- Interactive API documentation
- CORS enabled for web integration

### 🧠 Smart Algorithms
- **Semantic Embeddings**: Understands course content
- **Collaborative Filtering**: Learns from user patterns
- **Dijkstra's Algorithm**: Finds optimal paths
- **Evaluation Metrics**: Assesses quality

---

## 📁 Project Structure

```
skillsage/
├── frontend/dashboard.py       ← Run this for UI
├── src/app.py                  ← Run this for API
├── notebooks/demo.py           ← Run this for demo
├── requirements.txt            ← Dependencies
├── config.yaml                 ← Settings
└── docs/                       ← Documentation
```

---

## 🚀 Three Ways to Use SkillSage

### 1️⃣ Interactive Dashboard (Easiest)
```bash
streamlit run frontend/dashboard.py
```
- No coding required
- Visual interface
- Real-time updates

### 2️⃣ REST API (For Developers)
```bash
python -m uvicorn src.app:app --reload
```
- Programmatic access
- Integration-ready
- Swagger documentation at `http://localhost:8000/docs`

### 3️⃣ Demo Script (For Learning)
```bash
python notebooks/demo.py
```
- See all features in action
- Learn the API
- Validate functionality

---

## 💡 Example Workflows

### Workflow 1: Generate a Learning Path
1. Open dashboard: `streamlit run frontend/dashboard.py`
2. Generate synthetic data (sidebar)
3. Initialize models (sidebar)
4. Go to "Path Generator" tab
5. Enter skills and target role
6. View recommended path

### Workflow 2: Get Course Recommendations
1. Open dashboard
2. Go to "Recommendations" tab
3. Enter skills of interest
4. View top recommended courses

### Workflow 3: Analyze Your Data
1. Open dashboard
2. Go to "Analytics" tab
3. Explore skill distribution
4. View course statistics

---

## 🔧 Configuration

Edit `config.yaml` to customize:

```yaml
# Number of courses and learners
data:
  synthetic:
    num_courses: 100
    num_learners: 50

# API settings
api:
  port: 8000

# Model settings
models:
  recommender:
    top_k: 10
```

---

## 📖 Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **START_HERE.md** | This file | 5 min |
| **QUICKSTART.md** | Quick setup | 5 min |
| **README.md** | Full overview | 10 min |
| **SETUP.md** | Detailed setup | 15 min |
| **ARCHITECTURE.md** | System design | 20 min |
| **INDEX.md** | Complete index | 10 min |

---

## ❓ FAQ

**Q: Do I need Neo4j?**  
A: No, it's optional. The system works without it.

**Q: Can I use my own data?**  
A: Yes! Upload CSV files in the dashboard.

**Q: How fast is it?**  
A: Path generation takes 2-5 seconds. Recommendations are instant.

**Q: Can I deploy to production?**  
A: Yes! See SETUP.md for deployment options.

**Q: What if I get an error?**  
A: Check SETUP.md troubleshooting section.

---

## 🎓 Learning Resources

### Understanding the System
1. Read `README.md` for overview
2. Run `python notebooks/demo.py` to see features
3. Review `ARCHITECTURE.md` for design details
4. Check module docstrings for code details

### Using the API
1. Start server: `python -m uvicorn src.app:app --reload`
2. Open `http://localhost:8000/docs`
3. Try the `/generate-path/` endpoint
4. See response format and examples

### Customizing
1. Edit `config.yaml` for settings
2. Modify `src/recommender.py` for algorithms
3. Update `frontend/dashboard.py` for UI
4. Adjust `src/path_optimizer.py` for optimization

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Activate venv: `.\venv\Scripts\activate` |
| `Port already in use` | Change port in config.yaml |
| `Out of memory` | Reduce num_courses in config |
| `Slow first run` | Embeddings are cached after first run |
| `Neo4j connection error` | Disable Neo4j in config.yaml |

---

## 🎯 Next Steps

### Immediate (Now)
- [ ] Run the dashboard
- [ ] Generate a learning path
- [ ] Explore the interface

### Short Term (Today)
- [ ] Run the demo script
- [ ] Try the API
- [ ] Read the documentation

### Medium Term (This Week)
- [ ] Integrate your own data
- [ ] Customize the configuration
- [ ] Deploy locally

### Long Term (This Month)
- [ ] Deploy to production
- [ ] Integrate with other systems
- [ ] Fine-tune the models

---

## 📞 Getting Help

### Documentation
- **Overview**: See `README.md`
- **Setup Issues**: See `SETUP.md`
- **Architecture**: See `ARCHITECTURE.md`
- **Complete Index**: See `INDEX.md`

### Code Examples
- **Run Demo**: `python notebooks/demo.py`
- **Check Docstrings**: Read module docstrings
- **API Docs**: `http://localhost:8000/docs`

### Common Issues
- See `SETUP.md` troubleshooting section
- Check error messages carefully
- Review module docstrings

---

## 🎉 You're Ready!

Everything is set up and ready to go. Choose your next step:

### Option A: Visual Exploration (Recommended for First Time)
```bash
streamlit run frontend/dashboard.py
```

### Option B: See Everything in Action
```bash
python notebooks/demo.py
```

### Option C: API Integration
```bash
python -m uvicorn src.app:app --reload
# Then visit http://localhost:8000/docs
```

---

## 📊 What You Get

✅ **Personalized Learning Paths** - Optimized course sequences  
✅ **Smart Recommendations** - Based on skills and preferences  
✅ **Quality Metrics** - Coherence, efficiency, coverage  
✅ **Interactive Dashboard** - Beautiful, easy-to-use UI  
✅ **REST API** - For programmatic access  
✅ **Comprehensive Docs** - Everything explained  

---

## 🚀 Ready to Start?

### Right Now:
```bash
cd C:\Users\jayas\CascadeProjects\skillsage
.\venv\Scripts\activate
streamlit run frontend/dashboard.py
```

### In 5 minutes:
You'll have your first personalized learning path! 🎓

---

## 📝 Project Info

**Team**: Karthikaa Mikkilineni, Jayasurya Jayadevan  
**Version**: 0.1.0  
**Status**: ✅ Complete and Ready  
**License**: MIT  

---

## 🔗 Quick Links

| Resource | Command |
|----------|---------|
| Dashboard | `streamlit run frontend/dashboard.py` |
| API | `python -m uvicorn src.app:app --reload` |
| Demo | `python notebooks/demo.py` |
| Full Docs | See `README.md` |
| Setup Help | See `SETUP.md` |

---

**Let's get started! 🚀**

Run the dashboard now:
```bash
streamlit run frontend/dashboard.py
```

Questions? Check the documentation or run the demo script!
