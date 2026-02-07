#!/usr/bin/env python
"""
PatrolIQ - Example Full Pipeline Execution
Demonstrates complete workflow from data loading to analysis results
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.pipeline import CrimeAnalysisPipeline
from src.utils import print_dataframe_info, create_summary_report
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """
    Main execution function
    """
    
    # Path to data file
    data_file = "data/crimes.csv"
    output_dir = "results"
    
    # Check if data file exists
    if not os.path.exists(data_file):
        logger.warning(f"Data file not found at {data_file}")
        logger.info("""
        To download the Chicago crime dataset:
        1. Visit: https://data.cityofchicago.org/resource/ijzp-q8t2.csv
        2. Click 'Export' and select CSV format
        3. Save to: data/crimes.csv
        
        Or use curl:
        curl -o data/crimes.csv "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD"
        """)
        sys.exit(1)
    
    try:
        # Initialize pipeline
        logger.info("Initializing PatrolIQ Crime Analysis Pipeline...")
        pipeline = CrimeAnalysisPipeline()
        
        # Run full pipeline
        logger.info("Starting complete analysis workflow...")
        pipeline.run_full_pipeline(data_file)
        
        # Save results
        logger.info(f"Saving results to {output_dir}...")
        pipeline.save_results(output_dir)
        
        # Get and display results
        results = pipeline.get_results()
        
        logger.info("\n" + "="*80)
        logger.info("PIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
        logger.info("="*80)
        
        logger.info("\nGenerated Outputs:")
        logger.info(f"  ✅ Processed Data: {output_dir}/processed_data.csv")
        logger.info(f"  ✅ Clustering Models: {output_dir}/clustering_models.pkl")
        logger.info(f"  ✅ Dimensionality Reduction: {output_dir}/dimensionality_reduction.pkl")
        
        # Create summary report
        create_summary_report(results, f"{output_dir}/analysis_report.txt")
        logger.info(f"  ✅ Analysis Report: {output_dir}/analysis_report.txt")
        
        logger.info("\nNext Steps:")
        logger.info("  1. Review results in the results/ directory")
        logger.info("  2. Run the Streamlit app: streamlit run streamlit_app/app.py")
        logger.info("  3. View MLflow tracking: MLflow UI will show in terminal")
        logger.info("  4. Deploy to Streamlit Cloud for production access")
        
    except Exception as e:
        logger.error(f"Pipeline execution failed: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
