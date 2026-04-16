"""Run the Integrated Retail Sales Performance Tracking and Analysis System."""

from pathlib import Path

from src.config import (
    AGGREGATED_DIR,
    FIGURES_DIR,
    MODELS_DIR,
    PROCESSED_DATA_PATH,
    RAW_DATA_PATH,
)
from src.data.preprocessing import preprocess_retail_data
from src.eda.eda import run_eda
from src.models.customer_segmentation import run_customer_segmentation
from src.models.sales_forecasting import run_sales_forecasting


def main() -> None:

    for directory in (PROCESSED_DATA_PATH.parent, AGGREGATED_DIR, FIGURES_DIR, MODELS_DIR):
        Path(directory).mkdir(parents=True, exist_ok=True)

    print("Step 1: Data preprocessing")
    clean_data, aggregations = preprocess_retail_data(
        input_path=RAW_DATA_PATH,
        output_path=PROCESSED_DATA_PATH,
        aggregation_dir=AGGREGATED_DIR,
    )
    print(f"Clean rows: {len(clean_data):,}")
    print(f"Aggregations created: {', '.join(aggregations.keys())}")

    print("\nStep 2: Exploratory data analysis")
    figure_paths = run_eda(clean_data, output_dir=FIGURES_DIR)
    print(f"EDA figures created: {len(figure_paths)}")

    print("\nStep 3: Sales forecasting")
    forecast_results = run_sales_forecasting(clean_data, model_dir=MODELS_DIR, output_dir=AGGREGATED_DIR)
    print(f"Best model: {forecast_results['best_model']}")
    print(f"RMSE: {forecast_results['metrics']['rmse']:.2f}")
    print(f"R2: {forecast_results['metrics']['r2']:.3f}")

    print("\nStep 4: Customer segmentation and CLV")
    segmentation_results = run_customer_segmentation(
        clean_data,
        model_dir=MODELS_DIR,
        output_dir=AGGREGATED_DIR,
    )
    print(f"Customers segmented: {segmentation_results['customer_count']:,}")
    print(f"Silhouette score: {segmentation_results['silhouette_score']:.3f}")

    print("\nProject run complete.")
    print("Use reports/powerbi_dashboard_guide.md to build the dashboard.")


if __name__ == "__main__":
    main()
