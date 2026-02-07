# PatrolIQ Development Guidelines

## 🎯 Code Structure

### Module Organization

```
src/
├── __init__.py              # Package initialization
├── data_processor.py        # Data loading and cleaning (DataProcessor)
├── feature_engineer.py      # Feature creation (FeatureEngineer)
├── clustering.py            # Clustering algorithms (ClusteringAnalysis)
├── dimensionality_reduction.py  # PCA, t-SNE, UMAP (DimensionalityReduction)
├── mlflow_tracker.py        # MLflow tracking (MLflowTracker)
├── pipeline.py              # Main pipeline orchestration (CrimeAnalysisPipeline)
└── utils.py                 # Utility functions
```

## 📋 Class Hierarchy

### DataProcessor
- `load_data()` - Load CSV file
- `sample_data()` - Sample records
- `remove_duplicates()` - Remove duplicate rows
- `handle_missing_values()` - Fill or drop NaN values
- `validate_coordinates()` - Check geographic bounds
- `get_data_quality_report()` - Generate quality metrics

### FeatureEngineer
- `create_temporal_features()` - Extract hour, day, month, season
- `create_crime_severity_score()` - Map crime severity
- `create_geographic_features()` - Distance metrics
- `encode_categorical_features()` - Ordinal encoding
- `get_engineered_dataframe()` - Return processed data

### ClusteringAnalysis
- `prepare_data()` - Scale features
- `kmeans_clustering()` - K-Means algorithm
- `dbscan_clustering()` - DBSCAN algorithm
- `hierarchical_clustering()` - Hierarchical clustering
- `find_optimal_k()` - Elbow/silhouette method
- `get_metrics_summary()` - Evaluation metrics
- `get_labels()` - Retrieve cluster labels
- `get_model()` - Retrieve fitted model

### DimensionalityReduction
- `prepare_data()` - Scale features
- `apply_pca()` - Apply PCA
- `apply_tsne()` - Apply t-SNE
- `apply_umap()` - Apply UMAP (if available)
- `get_variance_explained()` - PCA explained variance
- `get_feature_importance()` - PCA feature loadings
- `get_summary()` - Method summary

### MLflowTracker
- `start_run()` - Begin MLflow run
- `log_parameters()` - Log hyperparameters
- `log_metrics()` - Log performance metrics
- `log_model()` - Save model to MLflow
- `log_clustering_experiment()` - Log full clustering run
- `log_dimensionality_reduction_experiment()` - Log reduction run
- `get_best_run()` - Retrieve best performing run

## 🛠️ Development Workflow

### Adding a New Feature

1. **Create method in appropriate module**
   ```python
   def my_new_feature(self, param1, param2):
       """Description"""
       # Implementation
       logger.info("Feature created")
       return result
   ```

2. **Add logging statements**
   ```python
   logger.info("Starting feature creation...")
   logger.info(f"Result: {result}")
   ```

3. **Add documentation**
   - Docstring with Args, Returns, Raises
   - Type hints for parameters and return values

4. **Test implementation**
   - Create test case if complex
   - Verify with sample data

### Adding a New Algorithm

1. **Implement in appropriate module**
   - Follow existing class structure
   - Use consistent naming conventions

2. **Add to pipeline if needed**
   - Update `CrimeAnalysisPipeline` class
   - Add method to execute algorithm

3. **Integrate MLflow tracking**
   - Log parameters and metrics
   - Save trained model

## 📊 Data Formats

### Input Data (crimes.csv)
- Columns: ID, Case Number, Date, Block, etc. (22 variables)
- Format: CSV
- Size: 500,000+ records
- Missing values: Handle appropriately

### Processed Data
- Added features: Hour, Day_of_Week, Season, etc.
- Encoded features: Numeric representations
- Normalized: Scaled to 0-1 range for clustering
- Format: CSV or Pickle

### Model Artifacts
- Clustering models: `.pkl` format
- Dimensionality reduction: `.pkl` format
- Configuration: `.yaml` format

## 🧪 Testing Best Practices

### Unit Testing
```python
def test_data_processor():
    processor = DataProcessor()
    df = processor.load_data("test_data.csv")
    assert len(df) > 0
```

### Integration Testing
```python
def test_full_pipeline():
    pipeline = CrimeAnalysisPipeline()
    pipeline.run_full_pipeline("data/crimes.csv")
    assert pipeline.df is not None
```

## 📈 Performance Optimization

### Memory Management
- Sample large datasets: `sample_size=500000`
- Use efficient data types (int32 instead of int64)
- Delete unused objects: `del df_old`

### Processing Speed
- Vectorize operations with NumPy/Pandas
- Use joblib for parallel processing
- Cache expensive computations

## 🔍 Debugging Tips

### Enable Debug Logging
```python
logging.basicConfig(level=logging.DEBUG)
```

### Check Intermediate Results
```python
print(df.head())
print(df.info())
print(df.describe())
```

### MLflow UI Inspection
```bash
mlflow ui --host 0.0.0.0 --port 5000
```

## 📝 Documentation Standards

### Docstring Format
```python
def function_name(param1: type, param2: type) -> return_type:
    """
    Short description.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When validation fails
        
    Example:
        >>> result = function_name(1, 2)
        >>> print(result)
    """
```

### Code Comments
- Use inline comments sparingly
- Explain "why" not "what"
- Keep comments up-to-date

## 🚀 Deployment Checklist

- [ ] All tests pass
- [ ] Logging configured
- [ ] Error handling implemented
- [ ] Models saved and versioned
- [ ] Requirements.txt updated
- [ ] Docker image builds
- [ ] Environment variables documented
- [ ] README updated
- [ ] Config file reviewed
- [ ] MLflow integration tested

## 📚 Resources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pandas API Reference](https://pandas.pydata.org/docs/)
- [MLflow Documentation](https://mlflow.org/docs/)
- [Streamlit API Reference](https://docs.streamlit.io/)
- [Docker Documentation](https://docs.docker.com/)

---

**Happy coding!** 🚀
