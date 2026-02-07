"""
PatrolIQ - Main Entry Point
Orchestrates the complete crime analysis workflow
"""

import argparse
import sys
import logging
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.pipeline import CrimeAnalysisPipeline
from src.utils import create_summary_report
import streamlit.cli as stcli

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def run_analysis(data_path: str, output_dir: str = "results"):
    """Run complete analysis pipeline"""
    logger.info("🚔 PatrolIQ - Starting Crime Analysis")
    
    try:
        pipeline = CrimeAnalysisPipeline()
        pipeline.run_full_pipeline(data_path)
        pipeline.save_results(output_dir)
        
        results = pipeline.get_results()
        create_summary_report(results, f"{output_dir}/analysis_report.txt")
        
        logger.info("✅ Analysis completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Analysis failed: {str(e)}", exc_info=True)
        sys.exit(1)


def run_streamlit():
    """Launch Streamlit application"""
    logger.info("🚀 Launching Streamlit Dashboard")
    
    sys.argv = [
        "streamlit",
        "run",
        "streamlit_app/app.py",
        "--logger.level=info"
    ]
    
    stcli.main()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="PatrolIQ - Smart Safety Analytics Platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py analyze --data data/crimes.csv
  python main.py streamlit
  python main.py help
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Run analysis pipeline")
    analyze_parser.add_argument(
        "--data", "-d",
        required=True,
        help="Path to crime dataset CSV"
    )
    analyze_parser.add_argument(
        "--output", "-o",
        default="results",
        help="Output directory for results"
    )
    
    # Streamlit command
    streamlit_parser = subparsers.add_parser("streamlit", help="Launch Streamlit dashboard")
    
    # MLflow command
    mlflow_parser = subparsers.add_parser("mlflow", help="Start MLflow UI")
    
    # Welcome/Help command
    help_parser = subparsers.add_parser("help", help="Show help and setup instructions")
    
    args = parser.parse_args()
    
    if args.command == "analyze":
        run_analysis(args.data, args.output)
    
    elif args.command == "streamlit":
        run_streamlit()
    
    elif args.command == "mlflow":
        logger.info("🎯 Starting MLflow tracking server...")
        logger.info("MLflow UI: http://localhost:5000")
        import os
        os.system("mlflow ui --host 0.0.0.0 --port 5000")
    
    elif args.command == "help":
        print("""
🚔 PatrolIQ - Smart Safety Analytics Platform
===============================================

📋 QUICK START GUIDE

1. Setup (Run once):
   bash setup.sh
   
2. Download Data:
   curl -o data/crimes.csv "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD"
   
3. Run Analysis:
   python main.py analyze --data data/crimes.csv
   
4. Launch Dashboard:
   python main.py streamlit
   
5. Monitor Experiments:
   python main.py mlflow

📚 DOCUMENTATION
- README.md - Project overview
- INSTALLATION.md - Detailed setup guide
- DEVELOPMENT.md - Development guidelines
- DEPLOYMENT.md - Deployment instructions

🔧 CONFIGURATION
- Edit config/config.yaml to customize parameters

🚀 DEPLOYMENT OPTIONS
- Streamlit Cloud (recommended)
- Docker containers
- AWS/GCP/Heroku

🎯 KEY DIRECTORIES
- data/ - Datasets
- src/ - Source code
- streamlit_app/ - Web application
- notebooks/ - Analysis notebooks
- models/ - Trained models
- results/ - Analysis outputs

📊 EXPECTED WORKFLOW
1. Data Processing & Cleaning
2. Exploratory Data Analysis (EDA)
3. Feature Engineering
4. Geographic Clustering (K-Means, DBSCAN, Hierarchical)
5. Temporal Pattern Analysis
6. Dimensionality Reduction (PCA, t-SNE)
7. MLflow Experiment Tracking
8. Interactive Streamlit Dashboard
9. Cloud Deployment

💡 TIPS
- Use virtual environment to avoid conflicts
- Keep data file updated with latest records
- Monitor MLflow for experiment benchmarking
- Use Streamlit Cloud for production deployment

📞 SUPPORT
Visit documentation files for detailed help
or explore code comments for implementation details

🚀 Happy analyzing! Make cities safer through data! 🛡️
        """)
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
