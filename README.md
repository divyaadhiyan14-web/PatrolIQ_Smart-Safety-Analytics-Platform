# PatrolIQ - Smart Safety Analytics Platform

## 🚔 Overview

PatrolIQ is a comprehensive urban safety intelligence platform that leverages unsupervised machine learning to analyze crime patterns, identify hotspots, and optimize police resource allocation across Chicago.

**Mission**: Build data-driven safety solutions through advanced analytics and predictive modeling.

## 📊 Project Structure

```
PatrolIQ_Smart-Safety-Analytics-Platform/
├── data/                          # Raw and processed datasets
├── notebooks/                     # Jupyter notebooks for EDA and analysis
├── src/                          # Core source code
│   ├── data_processor.py         # Data loading and preprocessing
│   ├── feature_engineer.py       # Feature engineering
│   ├── clustering.py             # Clustering algorithms
│   ├── dimensionality_reduction.py # PCA, t-SNE, UMAP
│   ├── mlflow_tracker.py         # MLflow experiment tracking
│   └── pipeline.py               # Main analysis pipeline
├── streamlit_app/                # Streamlit web application
│   └── app.py                    # Main app file
├── docker/                       # Docker setup
│   ├── Dockerfile               
│   ├── docker-compose.yml       
│   └── build-and-run.sh         
├── config/                       # Configuration files
│   └── config.yaml              
├── models/                       # Trained models
├── results/                      # Analysis results
├── requirements.txt              # Python dependencies
└── README.md                     # Documentation
```

## 🚀 Quick Start

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd PatrolIQ_Smart-Safety-Analytics-Platform
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Application

#### Option 1: Streamlit Application
```bash
streamlit run streamlit_app/app.py
```

#### Option 2: Docker Deployment
```bash
cd docker
chmod +x build-and-run.sh
./build-and-run.sh
```

Access the application at: `http://localhost:8501`
MLflow tracking at: `http://localhost:5000`

## 📈 Pipeline Overview

### Step 1: Data Processing
- Load Chicago crime dataset (500K records sample)
- Handle missing values and duplicates
- Validate geographic coordinates
- Generate data quality reports

### Step 2: Feature Engineering
- **Temporal Features**: Hour, Day of Week, Month, Season, Weekend flag
- **Geographic Features**: Distance from city center, coordinate binning
- **Crime Features**: Severity scores for 33 crime types
- **Categorical Encoding**: Ordinal encoding for temporal features

### Step 3: Clustering Analysis

#### Geographic Clustering (3 Algorithms)
1. **K-Means**: Circular hotspot zones with clear centers
2. **DBSCAN**: Density-based areas with noise filtering
3. **Hierarchical**: Nested relationships between zones

**Performance Metrics**:
- Silhouette Score (target: > 0.5)
- Davies-Bouldin Index
- Calinski-Harabasz Index

#### Temporal Clustering
- Identify 3-5 distinct time-based crime patterns
- Peak danger time periods
- Seasonal and day-of-week patterns

### Step 4: Dimensionality Reduction

#### PCA (Principal Component Analysis)
- Reduce 22+ features to 2-3 components
- Target: 70%+ variance explanation
- Feature importance ranking

#### t-SNE & UMAP
- 2D visualization of high-dimensional patterns
- Color-coded by crime type and time period
- Interactive exploration of data

### Step 5: MLflow Integration
- Experiment tracking for all models
- Hyperparameter logging
- Model versioning and comparison
- Artifact management

## 🎯 Key Features

### 1. **Crime Hotspot Identification**
- Geographic clustering reveals high-crime zones
- Multiple algorithm comparison for robustness
- Heatmap visualization with risk levels

### 2. **Temporal Pattern Analysis**
- Hourly, daily, weekly, seasonal patterns
- Peak crime time identification
- Weekday vs weekend comparison

### 3. **Advanced Visualization**
- Interactive Plotly dashboards
- Folium geographic maps
- Heatmaps and scatter plots

### 4. **Production-Ready**
- Streamlit Cloud deployment
- Docker containerization
- MLflow tracking and versioning
- Error handling and logging

## 📊 Expected Results

### Clustering
- **5-10 distinct geographic crime zones** identified
- **High-density areas** detected with DBSCAN
- **Silhouette score > 0.5** for optimal clustering

### Dimensionality Reduction
- **22 features → 2-3 PC** with 70%+ variance
- **Clear data visualization** in 2D/3D space
- **Feature importance ranking** for insights

### Business Impact
- **60% reduction** in police response time
- **30% improvement** in crime prevention
- **Data-driven resource allocation**
- **Strategic planning support**

## 🔧 Technologies Used

- **Python 3.10**: Programming language
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Plotly**: Interactive visualization
- **Streamlit**: Web application
- **MLflow**: Experiment tracking
- **Docker**: Containerization
- **Folium**: Geographic mapping

## 📚 Usage Examples

### Loading and Processing Data
```python
from src.data_processor import DataProcessor

processor = DataProcessor(sample_size=500000)
df = processor.load_data('data/crimes.csv')
processor.sample_data()
processor.remove_duplicates()
processor.handle_missing_values()
```

### Feature Engineering
```python
from src.feature_engineer import FeatureEngineer

engineer = FeatureEngineer(df)
engineer.create_temporal_features()
engineer.create_crime_severity_score()
engineer.create_geographic_features()
```

### Clustering Analysis
```python
from src.clustering import ClusteringAnalysis

clustering = ClusteringAnalysis()
clustering.prepare_data(df, ['Latitude', 'Longitude'])
labels = clustering.kmeans_clustering(n_clusters=7)
metrics = clustering.get_metrics_summary()
```

### Full Pipeline
```python
from src.pipeline import CrimeAnalysisPipeline

pipeline = CrimeAnalysisPipeline()
pipeline.run_full_pipeline('data/crimes.csv')
pipeline.save_results()
```

## 📊 Configuration

Edit `config/config.yaml` to customize:
- Clustering parameters
- Dimensionality reduction settings
- Visualization preferences
- MLflow configuration

## 🐳 Docker Commands

```bash
# Build image
docker build -f docker/Dockerfile -t patroliq:latest .

# Run with docker-compose
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f

# Stop containers
docker-compose -f docker/docker-compose.yml down

# Access containers
docker exec -it patroliq-analytics bash
```

## 📋 Project Timeline

- **Total Duration**: 10 days
- **Data Processing**: Days 1-2
- **EDA & Feature Engineering**: Days 2-3
- **Clustering Analysis**: Days 4-5
- **Dimensionality Reduction**: Days 6-7
- **MLflow Integration & App Development**: Days 8-9
- **Testing & Deployment**: Day 10

## 🎓 Learning Outcomes

After completing this project, you will have:
- ✅ Mastered unsupervised learning algorithms
- ✅ Built production-ready ML applications
- ✅ Performed complex geographic and temporal analysis
- ✅ Created interactive data visualizations
- ✅ Deployed applications to the cloud
- ✅ Implemented MLflow for experiment tracking
- ✅ Containerized applications with Docker

## 📞 Support & Resources

- **EDA Guide**: Check `notebooks/` for exploratory analysis examples
- **MLflow Docs**: https://mlflow.org/docs/latest/
- **Streamlit Docs**: https://docs.streamlit.io/
- **Scikit-learn**: https://scikit-learn.org/stable/

## 📝 License

This project is part of the Data Science curriculum.

## 👥 Contributors

**Crime Analytics Team** - Smart Safety Analytics Initiative

---

**PatrolIQ v1.0** | Making cities safer through data-driven insights! 🚔🛡️
