# SkillSage Quick Start Guide

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd C:\Users\jayas\CascadeProjects\skillsage
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Run the Dashboard
```bash
streamlit run frontend/dashboard.py
```
Opens at `http://localhost:8501`

### Step 3: Generate Data & Explore
1. In sidebar: Click "Generate Data" (default: 100 courses, 50 learners)
2. Click "Initialize Embedder & Optimizer"
3. Go to "Path Generator" tab
4. Enter your skills and target role
5. Click "Generate Path"

## What You Can Do

### 📊 Overview Tab
- View dataset statistics
- See course distribution by platform and difficulty
- Analyze rating distribution

### 🎯 Path Generator Tab
- Input current skills
- Specify target skills
- Get personalized learning path
- See path metrics (coherence, efficiency, coverage)

### 🔍 Recommendations Tab
- Get courses by skills
- Find similar courses
- View course details

### 📈 Analytics Tab
- Top skills in catalog
- Duration vs Rating analysis
- Course statistics

## API Usage

### Start API Server
```bash
python -m uvicorn src.app:app --reload
```

### Generate Learning Path
```bash
curl -X POST http://localhost:8000/generate-path/ \
  -H "Content-Type: application/json" \
  -d '{
    "current_skills": ["Python", "Statistics"],
    "target_role": "Data Scientist",
    "experience_level": "intermediate"
  }'
```

### View API Docs
Open `http://localhost:8000/docs` in browser

## Run Demo
```bash
python notebooks/demo.py
```
Shows all features in action

## Key Features

| Feature | Location | Time |
|---------|----------|------|
| Generate Path | Dashboard → Path Generator | 2-5s |
| Get Recommendations | Dashboard → Recommendations | 1-2s |
| View Analytics | Dashboard → Analytics | <1s |
| API Endpoint | POST /generate-path/ | 2-5s |

## Example Workflow

1. **Generate Synthetic Data**
   - 100 courses across 4 platforms
   - 50 learner profiles
   - 25+ unique skills

2. **Initialize Models**
   - Load Sentence-BERT embeddings
   - Build skill graph
   - Prepare recommender

3. **Generate Path**
   - Input: Python, Statistics
   - Target: Machine Learning, Deep Learning
   - Output: 3-5 course sequence

4. **Evaluate Path**
   - Coherence: 0.85 (good skill flow)
   - Efficiency: 0.78 (good duration/rating)
   - Coverage: 1.0 (all skills covered)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Model download slow | First run only, then cached |
| Out of memory | Reduce num_courses in sidebar |
| Port already in use | Change port: `streamlit run ... --server.port 8502` |
| Import errors | Ensure venv activated: `.\venv\Scripts\activate` |

## Next Steps

1. **Integrate Real Data**
   - Replace synthetic data with actual courses
   - Update learner profiles
   - Add job requirements

2. **Fine-tune Models**
   - Adjust embedding model
   - Tune recommendation weights
   - Customize path optimization

3. **Deploy**
   - Docker containerization
   - Cloud deployment (AWS/GCP/Azure)
   - Production database setup

## File Structure Quick Reference

```
skillsage/
├── frontend/dashboard.py      ← Run this for UI
├── src/app.py                 ← Run this for API
├── notebooks/demo.py          ← Run this for demo
├── requirements.txt           ← Install dependencies
├── config.yaml                ← Customize settings
├── README.md                  ← Full documentation
└── SETUP.md                   ← Detailed setup
```

## Common Commands

```bash
# Activate environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run frontend/dashboard.py

# Run API
python -m uvicorn src.app:app --reload

# Run demo
python notebooks/demo.py

# Deactivate environment
deactivate
```

## Support

- Check `README.md` for full documentation
- See `IMPLEMENTATION_SUMMARY.md` for architecture details
- Review `SETUP.md` for troubleshooting
- Run `demo.py` for feature showcase

---

**Ready to get started?** Run the dashboard now:
```bash
streamlit run frontend/dashboard.py
```
