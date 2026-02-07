# PatrolIQ - Installation and Setup Guide

## 📋 Prerequisites

- Python 3.9+ installed
- pip (Python package manager)
- Virtual environment (recommended)
- 2GB+ available disk space

## 🔧 Installation Steps

### 1. Environment Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
# Install core dependencies
pip install -r requirements.txt

# Install Streamlit specific packages
pip install -r streamlit_app/requirements.txt

# Optional: Install UMAP for additional dimensionality reduction
pip install umap-learn
```

### 3. Verify Installation

```bash
# Check Python version
python --version

# Check installed packages
pip list | grep -E "pandas|scikit-learn|streamlit|mlflow|plotly"
```

## 📊 Data Acquisition

### Download Chicago Crime Dataset

1. Visit: https://data.cityofchicago.org/resource/ijzp-q8t2.csv
2. Click "Export" (top right)
3. Select "CSV" format
4. Place file in `data/` directory

**Alternative: Download via API**

```bash
# Using curl
curl -o data/crimes.csv "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD"
```

## 🚀 Running the Application

### Option 1: Streamlit (Recommended for Development)

```bash
# Run Streamlit app
streamlit run streamlit_app/app.py

# The app opens automatically at http://localhost:8501
```

### Option 2: Docker (Production)

```bash
# Navigate to docker directory
cd docker

# Build and run
chmod +x build-and-run.sh
./build-and-run.sh

# Access at http://localhost:8501
```

### Option 3: Command Line (Jupyter Notebooks)

```bash
# Start Jupyter
jupyter notebook

# Navigate to notebooks/ directory and open EDA notebooks
```

## 🔄 Running the Analysis Pipeline

### Full Pipeline Execution

```python
from src.pipeline import CrimeAnalysisPipeline

# Initialize pipeline
pipeline = CrimeAnalysisPipeline()

# Run complete analysis
pipeline.run_full_pipeline('data/crimes.csv')

# Save results
pipeline.save_results('results/')

# View results
results = pipeline.get_results()
```

### Step-by-Step Execution

```python
from src.data_processor import DataProcessor
from src.feature_engineer import FeatureEngineer
from src.clustering import ClusteringAnalysis
from src.dimensionality_reduction import DimensionalityReduction

# Step 1: Data Processing
processor = DataProcessor(sample_size=500000)
df = processor.load_data('data/crimes.csv')
processor.sample_data()
processor.remove_duplicates()
processor.handle_missing_values()

# Step 2: Feature Engineering
engineer = FeatureEngineer(df)
df = engineer.create_temporal_features()
df = engineer.create_crime_severity_score()
df = engineer.create_geographic_features()

# Step 3: Clustering
clustering = ClusteringAnalysis()
clustering.prepare_data(df, ['Latitude', 'Longitude'])
kmeans_labels = clustering.kmeans_clustering(n_clusters=7)
dbscan_labels = clustering.dbscan_clustering(eps=0.03)

# Step 4: Dimensionality Reduction
dim_reduction = DimensionalityReduction()
numeric_features = df.select_dtypes(include=['number']).columns
dim_reduction.prepare_data(df, numeric_features)
pca_data = dim_reduction.apply_pca(variance_threshold=0.7)
tsne_data = dim_reduction.apply_tsne()
```

## 📊 Configuration

### Edit Configuration File

```yaml
# config/config.yaml

clustering:
  geographic:
    kmeans:
      default_clusters: 7
  
  temporal:
    kmeans:
      default_clusters: 4

dimensionality_reduction:
  pca:
    variance_threshold: 0.70
  tsne:
    perplexity: 30
```

## 🐳 Docker Setup (Optional)

### Build Docker Image

```bash
docker build -f docker/Dockerfile -t patroliq:latest .
```

### Run with Docker Compose

```bash
docker-compose -f docker/docker-compose.yml up -d
```

### Check Container Status

```bash
docker ps
docker logs patroliq-analytics
```

### Stop Containers

```bash
docker-compose -f docker/docker-compose.yml down
```

## ✅ Troubleshooting

### Issue: ModuleNotFoundError

**Solution**: Ensure virtual environment is activated and all packages installed
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: Data file not found

**Solution**: Check data directory location
```bash
ls -la data/
# Ensure crimes.csv or similar file exists
```

### Issue: Streamlit not starting

**Solution**: Check port availability
```bash
# Kill process on port 8501
lsof -ti:8501 | xargs kill -9

# Try alternate port
streamlit run streamlit_app/app.py --server.port 8502
```

### Issue: Out of memory

**Solution**: Reduce sample size
```python
processor = DataProcessor(sample_size=100000)  # Reduced from 500,000
```

## 📈 Next Steps

1. **Download Data**: Get Chicago crime dataset (see above)
2. **Run Pipeline**: Execute analysis with `pipeline.run_full_pipeline()`
3. **Launch App**: Start Streamlit dashboard
4. **Explore Results**: View clustering and dimensionality reduction outputs
5. **Deploy**: Push to Streamlit Cloud or deploy with Docker

## 🔗 Useful Resources

- **Scikit-learn**: https://scikit-learn.org/stable/
- **Streamlit**: https://docs.streamlit.io/
- **MLflow**: https://mlflow.org/docs/latest/
- **Plotly**: https://plotly.com/python/
- **Chicago Data Portal**: https://data.cityofchicago.org/

## 📞 Getting Help

- Check logs: `streamlit run streamlit_app/app.py --logger.level=debug`
- MLflow UI: Navigate to http://localhost:5000
- Review code comments in `src/` modules
- Check Jupyter notebooks for examples

---

**Happy analyzing!** 🚔📊
