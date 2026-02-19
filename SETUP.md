# SkillSage Setup Guide

## Prerequisites
- Python 3.8 or higher
- pip package manager
- (Optional) Neo4j database for graph-based features

## Installation

### 1. Create Virtual Environment
```bash
# Navigate to project directory
cd skillsage

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download Pre-trained Models
The Sentence-BERT model will be automatically downloaded on first use. This may take a few minutes.

## Running the Application

### Option 1: Streamlit Dashboard (Recommended for UI)
```bash
streamlit run frontend/dashboard.py
```
This will open an interactive web dashboard at `http://localhost:8501`

### Option 2: FastAPI Server
```bash
python -m uvicorn src.app:app --reload
```
The API will be available at `http://localhost:8000`
- Interactive API docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Option 3: Demo Script
```bash
python notebooks/demo.py
```
This runs a comprehensive demonstration of all features.

## Project Structure

```
skillsage/
├── src/                          # Core source code
│   ├── __init__.py
│   ├── app.py                   # FastAPI application
│   ├── data_loader.py           # Data loading & preprocessing
│   ├── embeddings.py            # Semantic embeddings (Sentence-BERT)
│   ├── graph_db.py              # Neo4j integration
│   ├── recommender.py           # Recommendation engines
│   ├── path_optimizer.py        # Learning path optimization (Dijkstra)
│   └── evaluation.py            # Evaluation metrics
├── frontend/
│   └── dashboard.py             # Streamlit dashboard
├── notebooks/
│   └── demo.py                  # Demo script
├── data/                        # Data directory
├── models/                      # Trained models & embeddings cache
├── docs/                        # Documentation
├── requirements.txt             # Python dependencies
├── config.yaml                  # Configuration file
├── README.md                    # Project overview
└── SETUP.md                     # This file
```

## Key Features

### 1. Data Processing Pipeline
- Load course data from multiple sources (Coursera, Udemy, edX)
- Preprocess and normalize data
- Generate synthetic data for testing

### 2. Semantic Embeddings
- Uses Sentence-BERT for contextual understanding
- Generates embeddings for courses, skills, and job descriptions
- Supports similarity search and semantic matching

### 3. Recommendation Systems
- **Content-Based**: Recommends courses based on skill embeddings
- **Collaborative Filtering**: Uses user-course interactions
- **Hybrid**: Combines both approaches for better recommendations

### 4. Learning Path Optimization
- Implements Dijkstra's algorithm for optimal path finding
- Considers skill prerequisites and course dependencies
- Optimizes for duration, rating, and skill coverage

### 5. Evaluation Metrics
- NDCG@k (Normalized Discounted Cumulative Gain)
- MRR (Mean Reciprocal Rank)
- Precision, Recall, F1-score
- Path coherence, efficiency, and skill coverage

### 6. Interactive Dashboard
- Real-time learning path generation
- Course recommendations
- Analytics and insights
- Progress tracking

## Configuration

Edit `config.yaml` to customize:
- Model parameters
- API settings
- Neo4j connection details
- Evaluation metrics

## API Endpoints

### Generate Learning Path
```
POST /generate-path/
Content-Type: application/json

{
  "current_skills": ["Python", "Statistics"],
  "target_role": "Data Scientist",
  "learning_goals": ["Machine Learning", "Deep Learning"],
  "experience_level": "intermediate"
}
```

### Response
```json
{
  "path_id": "path_123",
  "courses": [
    {
      "id": "course_1",
      "title": "Introduction to Python",
      "platform": "Coursera",
      "level": "Beginner",
      "duration": "4 weeks",
      "skills_covered": ["Python", "Programming Basics"]
    }
  ],
  "estimated_duration": "10 weeks",
  "skill_gaps": ["Machine Learning", "Data Visualization"]
}
```

## Neo4j Setup (Optional)

If you want to use the graph database features:

1. Install Neo4j Desktop or use Neo4j Cloud
2. Create a new database
3. Update `config.yaml` with connection details:
   ```yaml
   neo4j:
     uri: "bolt://localhost:7687"
     username: "neo4j"
     password: "your_password"
     enabled: true
   ```

## Troubleshooting

### Issue: Model download fails
**Solution**: Ensure you have internet connection. The model will be cached after first download.

### Issue: Neo4j connection error
**Solution**: Either disable Neo4j in config or ensure Neo4j service is running.

### Issue: Out of memory
**Solution**: Reduce `num_courses` and `num_learners` in config.yaml

### Issue: Slow recommendations
**Solution**: The first run generates embeddings. Subsequent runs will be faster due to caching.

## Performance Expectations

- **Data Loading**: ~1 second for 100 courses
- **Embedding Generation**: ~5-10 seconds for 100 courses
- **Path Generation**: ~2-5 seconds
- **Recommendations**: ~1-2 seconds

## Next Steps

1. **Explore the Dashboard**: Run `streamlit run frontend/dashboard.py`
2. **Try the Demo**: Run `python notebooks/demo.py`
3. **Integrate Real Data**: Replace synthetic data with actual course data
4. **Fine-tune Models**: Adjust parameters in `config.yaml`
5. **Deploy**: Use Docker or cloud platforms for production deployment

## Support & Documentation

- See `README.md` for project overview
- Check individual module docstrings for detailed documentation
- Run demo script for feature showcase

## License

MIT License
