"""Main entry point for Sales Analytics Dashboard"""

import sys
from pathlib import Path
import logging

from src.loader import DataLoader
from src.cleaner import DataCleaner
from src.analyzer import SalesAnalyzer
from src.charts import ChartGenerator
from src.report import ReportGenerator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)


def main():
    """Main pipeline execution"""
    logger.info("=" * 80)
    logger.info("SALES ANALYTICS DASHBOARD - PIPELINE EXECUTION")
    logger.info("=" * 80)

    try:
        loader = DataLoader()
        data = loader.load('data/sample_sales.csv')
        logger.info(f"Loaded data shape: {data.shape}")

        cleaner = DataCleaner(data)
        clean_data = cleaner.clean_all()
        logger.info(f"Cleaned data shape: {clean_data.shape}")
        logger.info(f"Cleaning report: {cleaner.get_report()}")

        analyzer = SalesAnalyzer(clean_data)

        logger.info("\n" + "=" * 80)
        logger.info("KEY PERFORMANCE INDICATORS")
        logger.info("=" * 80)
        kpis = analyzer.get_kpis()
        for key, value in kpis.items():
            if key != 'date_range':
                logger.info(f"{key}: {value}")
        logger.info(f"Date Range: {kpis['date_range']['start']} to {kpis['date_range']['end']}")

        logger.info("\n" + "=" * 80)
        logger.info("TOP PRODUCTS")
        logger.info("=" * 80)
        top_products = analyzer.top_products(n=5)
        logger.info(f"\n{top_products.to_string(index=False)}")

        logger.info("\n" + "=" * 80)
        logger.info("SALES BY CATEGORY")
        logger.info("=" * 80)
        by_category = analyzer.sales_by_category()
        logger.info(f"\n{by_category.to_string(index=False)}")

        logger.info("\n" + "=" * 80)
        logger.info("MONTHLY SALES COMPARISON")
        logger.info("=" * 80)
        monthly_comp = analyzer.month_over_month_comparison()
        logger.info(f"\n{monthly_comp.to_string(index=False)}")

        logger.info("\n" + "=" * 80)
        logger.info("GENERATING REPORTS")
        logger.info("=" * 80)

        report_gen = ReportGenerator()

        summary = analyzer.get_summary()

        dataframes_for_pdf = {
            'Monthly_Sales': summary['monthly_sales'],
            'Top_Products': summary['top_products'],
            'By_Category': summary['sales_by_category'],
            'By_Seller': summary['sales_by_seller'],
        }

        pdf_path = report_gen.generate_pdf_report(
            'sales_report.pdf',
            'Sales Analytics Report',
            summary,
            dataframes_for_pdf,
        )
        logger.info(f"PDF Report: {pdf_path}")

        dataframes_for_excel = {
            'Daily_Sales': summary['daily_sales'],
            'Monthly_Sales': summary['monthly_sales'],
            'Yearly_Sales': summary['yearly_sales'],
            'Top_Products': summary['top_products'],
            'By_Category': summary['sales_by_category'],
            'By_Seller': summary['sales_by_seller'],
        }

        excel_path = report_gen.generate_excel_report(
            'sales_report.xlsx',
            dataframes_for_excel,
        )
        logger.info(f"Excel Report: {excel_path}")

        txt_path = report_gen.generate_summary_report(summary)
        logger.info(f"Text Report: {txt_path}")

        logger.info("\n" + "=" * 80)
        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 80)
        logger.info("\nTo run the interactive dashboard:")
        logger.info("streamlit run src/app.py")

    except Exception as e:
        logger.error(f"Pipeline execution failed: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
