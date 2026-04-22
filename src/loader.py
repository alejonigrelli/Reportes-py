"""Module for loading sales data from CSV and Excel files"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Union, Optional, IO, Any
import logging
import io

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Load and validate sales data from various file formats"""

    SUPPORTED_FORMATS = ['.csv', '.xlsx', '.xls']

    def __init__(self):
        self.data: Optional[pd.DataFrame] = None
        self.original_data: Optional[pd.DataFrame] = None
        self.file_path: Optional[Union[Path, str]] = None

    def load(self, file_input: Union[str, Path, IO[Any]]) -> pd.DataFrame:
        """
        Load data from CSV or Excel file

        Args:
            file_input: Path to data file, Path object, or file-like object (Streamlit UploadedFile)

        Returns:
            DataFrame with loaded data

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file format not supported
        """
        try:
            extension, file_name = self._get_file_info(file_input)

            if extension not in self.SUPPORTED_FORMATS:
                raise ValueError(
                    f"Unsupported format: {extension}. "
                    f"Supported: {self.SUPPORTED_FORMATS}"
                )

            if extension == '.csv':
                self.data = pd.read_csv(file_input)
            elif extension in ['.xlsx', '.xls']:
                self.data = pd.read_excel(file_input)

            self.original_data = self.data.copy()
            self.file_path = file_name

            logger.info(
                f"Successfully loaded {len(self.data)} records from {file_name}"
            )
            self._log_structure()

            return self.data

        except Exception as e:
            logger.error(f"Error loading file: {str(e)}")
            raise

    def _get_file_info(self, file_input: Union[str, Path, IO[Any]]) -> tuple:
        """
        Extract file extension and name from various input types

        Returns:
            Tuple of (extension, file_name)
        """
        if isinstance(file_input, str):
            file_path = Path(file_input)
            if not file_path.exists():
                raise FileNotFoundError(f"File not found: {file_path}")
            return file_path.suffix.lower(), file_path.name

        elif isinstance(file_input, Path):
            if not file_input.exists():
                raise FileNotFoundError(f"File not found: {file_input}")
            return file_input.suffix.lower(), file_input.name

        else:
            if hasattr(file_input, 'name'):
                file_name = file_input.name
                extension = Path(file_name).suffix.lower()
                return extension, file_name
            else:
                raise ValueError("Invalid file input type")

    def _log_structure(self):
        """Log data structure information"""
        logger.info(f"Columns: {list(self.data.columns)}")
        logger.info(f"Data types:\n{self.data.dtypes}")
        logger.info(f"Shape: {self.data.shape}")
        logger.info(f"Missing values:\n{self.data.isnull().sum()}")

    def get_info(self) -> dict:
        """Get metadata about loaded data"""
        if self.data is None:
            return {}

        return {
            'rows': len(self.data),
            'columns': list(self.data.columns),
            'shape': self.data.shape,
            'memory_usage': self.data.memory_usage(deep=True).sum() / 1024 ** 2,
            'dtypes': self.data.dtypes.to_dict(),
            'missing_values': self.data.isnull().sum().to_dict(),
        }

    def reset(self):
        """Reset to original data"""
        if self.original_data is not None:
            self.data = self.original_data.copy()
            logger.info("Data reset to original state")


if __name__ == "__main__":
    loader = DataLoader()
    data = loader.load("data/sample_sales.csv")
    print(loader.get_info())
