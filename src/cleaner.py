"""Module for data cleaning and normalization"""

import pandas as pd
import numpy as np
from typing import Optional, List, Dict, Any
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataCleaner:
    """Clean and normalize sales data"""

    def __init__(self, data: pd.DataFrame):
        self.data = data.copy()
        self.original_data = data.copy()
        self.report = {'operations': []}

    def clean_all(self) -> pd.DataFrame:
        """Execute complete cleaning pipeline"""
        logger.info("Starting data cleaning pipeline...")

        self.remove_duplicates()
        self.handle_missing_values()
        self.standardize_date_columns()
        self.standardize_numeric_columns()
        self.standardize_text_columns()
        self.validate_ranges()

        logger.info("Data cleaning completed successfully")
        return self.data

    def remove_duplicates(self, subset: Optional[List[str]] = None) -> None:
        """Remove duplicate rows"""
        initial_count = len(self.data)
        self.data = self.data.drop_duplicates(subset=subset)
        removed = initial_count - len(self.data)

        self.report['operations'].append({
            'operation': 'remove_duplicates',
            'removed_rows': removed,
        })
        logger.info(f"Removed {removed} duplicate rows")

    def handle_missing_values(self, strategy: str = 'smart') -> None:
        """Handle missing values intelligently"""
        missing_before = self.data.isnull().sum().sum()

        for col in self.data.columns:
            if self.data[col].isnull().sum() > 0:
                if self.data[col].dtype in ['float64', 'int64']:
                    if strategy == 'smart':
                        self.data[col].fillna(self.data[col].median(), inplace=True)
                    elif strategy == 'mean':
                        self.data[col].fillna(self.data[col].mean(), inplace=True)
                    elif strategy == 'zero':
                        self.data[col].fillna(0, inplace=True)
                else:
                    self.data[col].fillna('Unknown', inplace=True)
                    logger.info(f"Filled missing values in '{col}' with median/Unknown")

        missing_after = self.data.isnull().sum().sum()
        self.report['operations'].append({
            'operation': 'handle_missing_values',
            'missing_before': missing_before,
            'missing_after': missing_after,
        })

    def standardize_date_columns(
        self,
        date_columns: Optional[List[str]] = None,
    ) -> None:
        """Standardize date columns to datetime format"""
        if date_columns is None:
            date_columns = self._infer_date_columns()

        for col in date_columns:
            if col not in self.data.columns:
                continue

            try:
                self.data[col] = pd.to_datetime(
                    self.data[col],
                    errors='coerce',
                    infer_datetime_format=True,
                )
                logger.info(f"Standardized date column: {col}")
            except Exception as e:
                logger.warning(f"Could not standardize {col}: {str(e)}")

        self.report['operations'].append({
            'operation': 'standardize_dates',
            'columns': date_columns,
        })

    def _infer_date_columns(self) -> List[str]:
        """Infer which columns are dates"""
        date_keywords = ['date', 'time', 'created', 'updated', 'timestamp']
        return [col for col in self.data.columns
                if any(keyword in col.lower() for keyword in date_keywords)]

    def standardize_numeric_columns(
        self,
        numeric_columns: Optional[List[str]] = None,
    ) -> None:
        """Convert columns to numeric types"""
        if numeric_columns is None:
            numeric_columns = self._infer_numeric_columns()

        for col in numeric_columns:
            if col not in self.data.columns:
                continue

            try:
                self.data[col] = pd.to_numeric(
                    self.data[col],
                    errors='coerce',
                )
                logger.info(f"Standardized numeric column: {col}")
            except Exception as e:
                logger.warning(f"Could not standardize {col}: {str(e)}")

        self.report['operations'].append({
            'operation': 'standardize_numeric',
            'columns': numeric_columns,
        })

    def _infer_numeric_columns(self) -> List[str]:
        """Infer which columns should be numeric"""
        numeric_keywords = ['price', 'amount', 'cost', 'quantity', 'sales', 'total',
                           'revenue', 'value']
        return [col for col in self.data.columns
                if any(keyword in col.lower() for keyword in numeric_keywords)]

    def standardize_text_columns(self) -> None:
        """Standardize text columns (trim, lowercase)"""
        for col in self.data.select_dtypes(include=['object']).columns:
            if col not in self._infer_date_columns():
                self.data[col] = self.data[col].str.strip()
                self.data[col] = self.data[col].str.title()
                logger.info(f"Standardized text column: {col}")

        self.report['operations'].append({
            'operation': 'standardize_text',
        })

    def validate_ranges(self) -> None:
        """Validate that numeric values are in reasonable ranges"""
        numeric_cols = self.data.select_dtypes(include=['float64', 'int64']).columns

        for col in numeric_cols:
            negative_count = (self.data[col] < 0).sum()
            if negative_count > 0:
                logger.warning(f"Column '{col}' has {negative_count} negative values")

        self.report['operations'].append({
            'operation': 'validate_ranges',
        })

    def normalize_category(
        self,
        column: str,
        mapping: Optional[Dict[str, str]] = None,
    ) -> None:
        """Normalize category values"""
        if column not in self.data.columns:
            logger.warning(f"Column '{column}' not found")
            return

        if mapping:
            self.data[column] = self.data[column].map(mapping)

        logger.info(f"Normalized category: {column}")

    def get_report(self) -> Dict[str, Any]:
        """Get cleaning report"""
        return {
            'original_shape': self.original_data.shape,
            'final_shape': self.data.shape,
            'operations': self.report['operations'],
            'rows_removed': len(self.original_data) - len(self.data),
        }


if __name__ == "__main__":
    df = pd.read_csv("data/sample_sales.csv")
    cleaner = DataCleaner(df)
    clean_df = cleaner.clean_all()
    print(cleaner.get_report())
