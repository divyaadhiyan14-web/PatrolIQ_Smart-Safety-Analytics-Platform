"""
MLflow Integration Module
Handles experiment tracking and model management with MLflow
"""

import mlflow
import mlflow.sklearn
import json
import logging
from typing import Dict, Any
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MLflowTracker:
    """Manage MLflow experiment tracking"""
    
    def __init__(self, experiment_name: str = "PatrolIQ_Crime_Analysis", 
                 tracking_uri: str = "./mlruns"):
        """
        Initialize MLflow tracker
        
        Args:
            experiment_name: Name of the experiment
            tracking_uri: URI of MLflow tracking server
        """
        self.experiment_name = experiment_name
        self.tracking_uri = tracking_uri
        
        mlflow.set_tracking_uri(tracking_uri)
        
        # Create or get experiment
        try:
            self.experiment_id = mlflow.create_experiment(experiment_name)
            logger.info(f"Created new experiment: {experiment_name}")
        except:
            exp = mlflow.get_experiment_by_name(experiment_name)
            if exp:
                self.experiment_id = exp.experiment_id
                logger.info(f"Using existing experiment: {experiment_name}")
            else:
                raise
    
    def start_run(self, run_name: str = None) -> str:
        """
        Start a new MLflow run
        
        Args:
            run_name: Name for the run
            
        Returns:
            Run ID
        """
        if run_name is None:
            run_name = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        run = mlflow.start_run(experiment_id=self.experiment_id, run_name=run_name)
        logger.info(f"Started MLflow run: {run_name}")
        
        return run.info.run_id
    
    def log_parameters(self, params: Dict[str, Any]):
        """
        Log parameters to MLflow
        
        Args:
            params: Dictionary of parameters
        """
        for key, value in params.items():
            if isinstance(value, (int, float, str, bool)):
                mlflow.log_param(key, value)
            else:
                mlflow.log_param(key, str(value))
        
        logger.info(f"Logged {len(params)} parameters")
    
    def log_metrics(self, metrics: Dict[str, float]):
        """
        Log metrics to MLflow
        
        Args:
            metrics: Dictionary of metrics with numeric values
        """
        for key, value in metrics.items():
            if isinstance(value, (int, float)):
                mlflow.log_metric(key, float(value))
        
        logger.info(f"Logged {len(metrics)} metrics")
    
    def log_model(self, model, model_name: str):
        """
        Log a model to MLflow
        
        Args:
            model: Trained model object
            model_name: Name for the model
        """
        mlflow.sklearn.log_model(model, model_name)
        logger.info(f"Logged model: {model_name}")
    
    def log_dict(self, data: Dict, artifact_name: str):
        """
        Log a dictionary as JSON artifact
        
        Args:
            data: Dictionary to log
            artifact_name: Name for the artifact file
        """
        with open(f"{artifact_name}.json", "w") as f:
            json.dump(data, f, indent=2)
        
        mlflow.log_artifact(f"{artifact_name}.json")
        logger.info(f"Logged artifact: {artifact_name}")
    
    def end_run(self):
        """End the current MLflow run"""
        mlflow.end_run()
        logger.info("Ended MLflow run")
    
    def log_clustering_experiment(self, algorithm_name: str, 
                                 parameters: Dict,
                                 metrics: Dict,
                                 model: Any = None):
        """
        Log a complete clustering experiment
        
        Args:
            algorithm_name: Name of clustering algorithm
            parameters: Algorithm parameters
            metrics: Performance metrics
            model: Fitted model object
        """
        run_name = f"Clustering_{algorithm_name}_{datetime.now().strftime('%H%M%S')}"
        self.start_run(run_name)
        
        self.log_parameters({**parameters, 'algorithm': algorithm_name})
        self.log_metrics(metrics)
        
        if model is not None:
            self.log_model(model, f"{algorithm_name}_model")
        
        self.end_run()
        
        logger.info(f"Logged clustering experiment: {algorithm_name}")
    
    def log_dimensionality_reduction_experiment(self, method_name: str,
                                               parameters: Dict,
                                               metrics: Dict,
                                               model: Any = None):
        """
        Log a dimensionality reduction experiment
        
        Args:
            method_name: Name of method (PCA, tSNE, UMAP)
            parameters: Method parameters
            metrics: Performance metrics
            model: Fitted model object
        """
        run_name = f"DimReduction_{method_name}_{datetime.now().strftime('%H%M%S')}"
        self.start_run(run_name)
        
        self.log_parameters({**parameters, 'method': method_name})
        self.log_metrics(metrics)
        
        if model is not None:
            self.log_model(model, f"{method_name}_model")
        
        self.end_run()
        
        logger.info(f"Logged dimensionality reduction experiment: {method_name}")
    
    def get_best_run(self, metric_name: str = "silhouette_score") -> Dict:
        """
        Get the best run based on a metric
        
        Args:
            metric_name: Metric to compare
            
        Returns:
            Best run information
        """
        runs = mlflow.search_runs(experiment_ids=[self.experiment_id])
        
        if runs.empty:
            logger.warning("No runs found in experiment")
            return None
        
        best_run = runs.loc[runs[f"metrics.{metric_name}"].idxmax()]
        return best_run.to_dict()
