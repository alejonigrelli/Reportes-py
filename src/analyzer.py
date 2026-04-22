"""Module for sales data analysis"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SalesAnalyzer:
    """Comprehensive sales data analysis"""

    def __init__(self, data: pd.DataFrame):
        self.data = data
        self._validate_data()

    def _validate_data(self) -> None:
        """Validate that required columns exist"""
        required_keywords = ['date', 'amount', 'quantity']
        found_keywords = False

        for keyword in required_keywords:
            if any(keyword.lower() in col.lower() for col in self.data.columns):
                found_keywords = True
                break

        if not found_keywords:
            logger.warning("Data might be missing expected columns")

    def get_date_column(self) -> str:
        """Find date column"""
        date_keywords = ['date', 'time', 'created', 'order_date', 'sales_date']
        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in date_keywords):
                return col
        raise ValueError("No date column found")

    def get_amount_column(self) -> str:
        """Find amount/sales column"""
        amount_keywords = ['amount', 'sales', 'revenue', 'total', 'price', 'value']
        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in amount_keywords):
                return col
        raise ValueError("No amount column found")

    def get_quantity_column(self) -> str:
        """Find quantity column"""
        qty_keywords = ['quantity', 'qty', 'units', 'count']
        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in qty_keywords):
                return col
        return None

    def total_sales(self) -> float:
        """Calculate total sales"""
        amount_col = self.get_amount_column()
        return self.data[amount_col].sum()

    def total_transactions(self) -> int:
        """Count total transactions"""
        return len(self.data)

    def total_quantity(self) -> float:
        """Calculate total quantity sold"""
        try:
            qty_col = self.get_quantity_column()
            if qty_col:
                return self.data[qty_col].sum()
        except:
            pass
        return 0

    def average_transaction_value(self) -> float:
        """Calculate average transaction value (ticket promedio)"""
        total = self.total_sales()
        count = self.total_transactions()
        return total / count if count > 0 else 0

    def sales_by_day(self) -> pd.DataFrame:
        """Get sales aggregated by day"""
        date_col = self.get_date_column()
        amount_col = self.get_amount_column()

        daily_sales = self.data.groupby(
            pd.Grouper(key=date_col, freq='D')
        )[amount_col].agg(['sum', 'count', 'mean']).reset_index()

        daily_sales.columns = ['date', 'total_sales', 'transactions', 'avg_value']
        return daily_sales.sort_values('date')

    def sales_by_month(self) -> pd.DataFrame:
        """Get sales aggregated by month"""
        date_col = self.get_date_column()
        amount_col = self.get_amount_column()

        monthly_sales = self.data.groupby(
            pd.Grouper(key=date_col, freq='M')
        )[amount_col].agg(['sum', 'count', 'mean']).reset_index()

        monthly_sales.columns = ['date', 'total_sales', 'transactions', 'avg_value']
        return monthly_sales.sort_values('date')

    def sales_by_year(self) -> pd.DataFrame:
        """Get sales aggregated by year"""
        date_col = self.get_date_column()
        amount_col = self.get_amount_column()

        yearly_sales = self.data.groupby(
            pd.Grouper(key=date_col, freq='Y')
        )[amount_col].agg(['sum', 'count', 'mean']).reset_index()

        yearly_sales.columns = ['date', 'total_sales', 'transactions', 'avg_value']
        return yearly_sales.sort_values('date')

    def top_products(self, n: int = 10) -> pd.DataFrame:
        """Get top N products by sales"""
        product_keywords = ['product', 'item', 'name', 'sku']
        product_col = None

        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in product_keywords):
                product_col = col
                break

        if not product_col:
            logger.warning("No product column found")
            return pd.DataFrame()

        amount_col = self.get_amount_column()

        top_prod = self.data.groupby(product_col).agg({
            amount_col: ['sum', 'count', 'mean']
        }).reset_index()

        top_prod.columns = ['product', 'total_sales', 'quantity', 'avg_value']
        return top_prod.sort_values('total_sales', ascending=False).head(n)

    def sales_by_category(self) -> pd.DataFrame:
        """Get sales by product category"""
        category_keywords = ['category', 'type', 'class', 'segment']
        category_col = None

        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in category_keywords):
                category_col = col
                break

        if not category_col:
            logger.warning("No category column found")
            return pd.DataFrame()

        amount_col = self.get_amount_column()

        cat_sales = self.data.groupby(category_col).agg({
            amount_col: ['sum', 'count', 'mean']
        }).reset_index()

        cat_sales.columns = ['category', 'total_sales', 'transactions', 'avg_value']
        return cat_sales.sort_values('total_sales', ascending=False)

    def sales_by_seller(self) -> pd.DataFrame:
        """Get sales by seller"""
        seller_keywords = ['seller', 'salesperson', 'vendor', 'agent']
        seller_col = None

        for col in self.data.columns:
            if any(keyword in col.lower() for keyword in seller_keywords):
                seller_col = col
                break

        if not seller_col:
            logger.warning("No seller column found")
            return pd.DataFrame()

        amount_col = self.get_amount_column()

        seller_sales = self.data.groupby(seller_col).agg({
            amount_col: ['sum', 'count', 'mean']
        }).reset_index()

        seller_sales.columns = ['seller', 'total_sales', 'transactions', 'avg_value']
        return seller_sales.sort_values('total_sales', ascending=False)

    def month_over_month_comparison(self) -> pd.DataFrame:
        """Compare sales month over month"""
        monthly = self.sales_by_month()

        if len(monthly) < 2:
            logger.warning("Not enough months for comparison")
            return monthly

        monthly['mom_change'] = monthly['total_sales'].diff()
        monthly['mom_change_pct'] = monthly['total_sales'].pct_change() * 100

        return monthly

    def get_kpis(self) -> Dict[str, Any]:
        """Get key performance indicators"""
        return {
            'total_sales': self.total_sales(),
            'total_transactions': self.total_transactions(),
            'total_quantity': self.total_quantity(),
            'average_transaction_value': self.average_transaction_value(),
            'date_range': {
                'start': self.data[self.get_date_column()].min(),
                'end': self.data[self.get_date_column()].max(),
            }
        }

    def get_summary(self) -> Dict[str, Any]:
        """Get complete analysis summary"""
        return {
            'kpis': self.get_kpis(),
            'daily_sales': self.sales_by_day(),
            'monthly_sales': self.sales_by_month(),
            'yearly_sales': self.sales_by_year(),
            'top_products': self.top_products(),
            'sales_by_category': self.sales_by_category(),
            'sales_by_seller': self.sales_by_seller(),
        }


if __name__ == "__main__":
    df = pd.read_csv("data/sample_sales.csv")
    analyzer = SalesAnalyzer(df)
    print(analyzer.get_kpis())
