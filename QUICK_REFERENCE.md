## 🚔 PatrolIQ - Quick Reference Guide

### 🚀 Getting Started (3 Steps)

```bash
# 1. Setup environment
bash setup.sh

# 2. Download data
curl -o data/crimes.csv "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD"

# 3. Launch app
streamlit run streamlit_app/app.py
```

---

## 🎯 Key Commands

### Using main.py CLI
```bash
# Show help
python main.py help

# Run analysis pipeline
python main.py analyze --data data/crimes.csv --output results

# Launch Streamlit dashboard
python main.py streamlit

# Start MLflow tracking
python main.py mlflow
```

### Direct Pipeline Execution
```bash
python run_pipeline.py
```

### Docker Deployment
```bash
cd docker
bash build-and-run.sh

# Or manually:
docker build -f docker/Dockerfile -t patroliq:latest .
docker-compose -f docker-compose.yml up -d
```

### Streamlit App
```bash
streamlit run streamlit_app/app.py
# Access at: http://localhost:8501
```

### MLflow Dashboard
```bash
mlflow ui
# Access at: http://localhost:5000
```

---

## 📚 Common Development Tasks

### Data Processing
```python
from src.data_processor import DataProcessor

processor = DataProcessor(sample_size=500000)
df = processor.load_data('data/crimes.csv')
processor.sample_data()
processor.remove_duplicates()
processor.handle_missing_values()
quality_report = processor.get_data_quality_report()
```

### Feature Engineering
```python
from src.feature_engineer import FeatureEngineer

engineer = FeatureEngineer(df)
engineer.create_temporal_features()
engineer.create_crime_severity_score()
engineer.create_geographic_features()
engineer.encode_categorical_features()
df = engineer.get_engineered_dataframe()
```

### Clustering
```python
from src.clustering import ClusteringAnalysis

clustering = ClusteringAnalysis()
clustering.prepare_data(df, ['Latitude', 'Longitude'])
kmeans_labels = clustering.kmeans_clustering(n_clusters=7)
dbscan_labels = clustering.dbscan_clustering(eps=0.03)
metrics = clustering.get_metrics_summary()
```

### Dimensionality Reduction
```python
from src.dimensionality_reduction import DimensionalityReduction

dr = DimensionalityReduction()
numeric_features = df.select_dtypes(include=['number']).columns
dr.prepare_data(df, numeric_features)
pca_data = dr.apply_pca(variance_threshold=0.7)
tsne_data = dr.apply_tsne()
summary = dr.get_summary()
```

### Full Pipeline
```python
from src.pipeline import CrimeAnalysisPipeline

pipeline = CrimeAnalysisPipeline()
pipeline.run_full_pipeline('data/crimes.csv')
pipeline.save_results('results/')
results = pipeline.get_results()
```

### MLflow Experiment Tracking
```python
from src.mlflow_tracker import MLflowTracker

tracker = MLflowTracker(experiment_name="PatrolIQ_Analysis")
tracker.start_run("my_experiment")
tracker.log_parameters({'n_clusters': 7, 'algorithm': 'kmeans'})
tracker.log_metrics({'silhouette_score': 0.52, 'davies_bouldin': 1.23})
tracker.log_model(kmeans_model, 'kmeans_model')
tracker.end_run()
```

### Utilities
```python
from src.utils import (
    load_config,
    get_crime_severity_levels,
    print_dataframe_info,
    get_temporal_statistics,
    save_model,
    load_model,
    create_summary_report
)

config = load_config('config/config.yaml')
severity_map = get_crime_severity_levels()
stats = get_temporal_statistics(df)
```

---

## 🔧 Configuration

### Edit Main Configuration
```bash
nano config/config.yaml
```

### Key Configuration Parameters
- `data.sample_size`: Number of records (default: 500000)
- `clustering.geographic.kmeans.default_clusters`: K value (default: 7)
- `dimensionality_reduction.pca.variance_threshold`: PCA target (default: 0.70)
- `mlflow.experiment_name`: Experiment name

---

## 📊 File Locations

```
Project Root
├── data/                    # Input/output data
├── notebooks/              # Jupyter notebooks
├── src/                    # Python modules
├── streamlit_app/          # Web application
├── docker/                 # Docker files
├── config/config.yaml      # Configuration
├── models/                 # Trained models
├── results/                # Analysis outputs
└── mlruns/                 # MLflow tracking
```

---

## 🐛 Troubleshooting

### Problem: ModuleNotFoundError
```bash
# Activate virtual environment
source venv/bin/activate
pip install -r requirements.txt
```

### Problem: Data file not found
```bash
# Check data directory
ls -la data/

# Download data
curl -o data/crimes.csv "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD"
```

### Problem: Port already in use
```bash
# Find and kill process on port 8501
lsof -ti:8501 | xargs kill -9

# Use different port
streamlit run streamlit_app/app.py --server.port 8502
```

### Problem: Out of memory
```python
# Reduce sample size in code
processor = DataProcessor(sample_size=100000)
```

### Problem: Docker build issues
```bash
# Clear cache and rebuild
docker system prune -a
docker build -f docker/Dockerfile -t patroliq:latest --no-cache .
```

---

## 📈 Performance Monitoring

### Check MLflow Experiments
```bash
mlflow ui
# Open: http://localhost:5000
```

### Monitor Processing Time
```python
import time
start = time.time()
# Your code here
elapsed = time.time() - start
print(f"Elapsed: {elapsed:.2f} seconds")
```

### Profile Code Performance
```python
import cProfile
cProfile.run('pipeline.run_full_pipeline("data/crimes.csv")')
```

---

## 🚀 Deployment Checklist

- [ ] Git repository updated
- [ ] All tests passing
- [ ] requirements.txt updated
- [ ] Docker image built
- [ ] Environment variables set
- [ ] Data source accessible
- [ ] MLflow server running
- [ ] Streamlit secrets configured
- [ ] Documentation reviewed
- [ ] Performance validated

---

## 📞 Getting Help

1. **Check Documentation**
   - README.md - Overview
   - INSTALLATION.md - Setup
   - DEVELOPMENT.md - Coding
   - DEPLOYMENT.md - Deployment

2. **Review Code Comments**
   - Docstrings explain functions
   - Inline comments clarify logic

3. **Check Logs**
   - Console output during execution
   - MLflow UI for experiments
   - Streamlit server logs

4. **Test Individual Components**
   - Test each module separately
   - Use print statements for debugging
   - Check intermediate outputs

---

## 🎯 Quick Debugging Tips

```python
# Print dataframe info
from src.utils import print_dataframe_info
print_dataframe_info(df, "My DataFrame")

# Get temporal statistics
stats = get_temporal_statistics(df)
print(stats)

# Evaluate clustering
from src.utils import evaluate_clustering
metrics = evaluate_clustering(labels, X)
print(metrics)

# Format results table
from src.utils import format_results_table
report_df = format_results_table(results_dict)
print(report_df)
```

---

## 📚 Useful Resources

- **Scikit-learn Docs**: https://scikit-learn.org/stable/
- **Pandas Docs**: https://pandas.pydata.org/docs/
- **Streamlit Docs**: https://docs.streamlit.io/
- **MLflow Docs**: https://mlflow.org/docs/latest/
- **Plotly Docs**: https://plotly.com/python/
- **Docker Docs**: https://docs.docker.com/

---

## ⚡ Performance Goals

| Task | Target Time | Actual |
|------|------------|--------|
| Load 500K records | < 30s | - |
| Data cleaning | < 1 min | - |
| Feature engineering | < 2 min | - |
| K-Means clustering | < 5 min | - |
| DBSCAN clustering | < 10 min | - |
| PCA analysis | < 30s | - |
| t-SNE visualization | < 2 min | - |
| Streamlit load | < 2s | - |
| Dashboard interaction | < 1s | - |

---

## 🌟 Pro Tips

1. **Use Caching**
   ```python
   @st.cache_data
   def load_data():
       return pd.read_csv('data.csv')
   ```

2. **Optimize Memory**
   - Use appropriate data types
   - Delete unused dataframes
   - Use generators for large datasets

3. **Improve Performance**
   - Vectorize operations with NumPy
   - Use joblib for parallel processing
   - Profile code to find bottlenecks

4. **Better Debugging**
   - Use logging module
   - Add intermediate checkpoints
   - Create unit tests

5. **Streamline Workflow**
   - Use hot reload: `streamlit run app.py --logger.level=debug`
   - Create custom types and functions
   - Share utilities across modules

---

**PatrolIQ v1.0** | Ready to analyze crime and make cities safer! 🚔
