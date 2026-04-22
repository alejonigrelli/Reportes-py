"""Streamlit web application for Sales Analytics Dashboard"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime, timedelta
import logging

from loader import DataLoader
from cleaner import DataCleaner
from analyzer import SalesAnalyzer
from charts import ChartGenerator
from report import ReportGenerator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        border-left: 5px solid #1f4788;
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #1f4788;
    }
    .metric-label {
        font-size: 12px;
        color: #666;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'data' not in st.session_state:
        st.session_state.data = None
    if 'analyzer' not in st.session_state:
        st.session_state.analyzer = None
    if 'chart_gen' not in st.session_state:
        st.session_state.chart_gen = ChartGenerator()


def display_header():
    """Display application header"""
    st.title("📊 Sales Analytics Dashboard")
    st.markdown("Professional sales data analysis and visualization platform")


def display_sidebar():
    """Display sidebar navigation and controls"""
    st.sidebar.title("Navigation")

    with st.sidebar.expander("📤 Data Upload", expanded=True):
        uploaded_file = st.file_uploader(
            "Upload CSV or Excel file",
            type=['csv', 'xlsx', 'xls'],
        )

        if uploaded_file is not None:
            try:
                loader = DataLoader()
                data = loader.load(uploaded_file)

                cleaner = DataCleaner(data)
                cleaned_data = cleaner.clean_all()

                st.session_state.data = cleaned_data
                st.session_state.analyzer = SalesAnalyzer(cleaned_data)

                st.sidebar.success(f"✅ Loaded {len(cleaned_data)} records")
                st.sidebar.info(f"Cleaning report:\n{cleaner.get_report()}")

            except Exception as e:
                st.sidebar.error(f"❌ Error loading file: {str(e)}")

    st.sidebar.markdown("---")

    if st.session_state.analyzer:
        st.sidebar.title("Export Options")
        col1, col2 = st.sidebar.columns(2)

        with col1:
            if st.button("📄 PDF Report"):
                try:
                    gen = ReportGenerator()
                    summary = st.session_state.analyzer.get_summary()
                    dataframes = {
                        'Monthly_Sales': summary['monthly_sales'],
                        'Top_Products': summary['top_products'],
                        'By_Category': summary['sales_by_category'],
                    }
                    pdf_path = gen.generate_pdf_report(
                        'report.pdf',
                        'Sales Analytics Report',
                        summary,
                        dataframes,
                    )
                    st.sidebar.success(f"✅ PDF saved to {pdf_path}")
                except Exception as e:
                    st.sidebar.error(f"❌ Error generating PDF: {str(e)}")

        with col2:
            if st.button("📊 Excel Report"):
                try:
                    gen = ReportGenerator()
                    summary = st.session_state.analyzer.get_summary()
                    dataframes = {
                        'Monthly_Sales': summary['monthly_sales'],
                        'Daily_Sales': summary['daily_sales'],
                        'Top_Products': summary['top_products'],
                        'By_Category': summary['sales_by_category'],
                        'By_Seller': summary['sales_by_seller'],
                    }
                    excel_path = gen.generate_excel_report('report.xlsx', dataframes)
                    st.sidebar.success(f"✅ Excel saved to {excel_path}")
                except Exception as e:
                    st.sidebar.error(f"❌ Error generating Excel: {str(e)}")


def display_kpis():
    """Display key performance indicators"""
    if not st.session_state.analyzer:
        st.info("📌 Upload data to get started")
        return

    kpis = st.session_state.analyzer.get_kpis()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Sales",
            f"${kpis['total_sales']:,.2f}",
            delta=None,
        )

    with col2:
        st.metric(
            "Total Transactions",
            f"{kpis['total_transactions']:,}",
            delta=None,
        )

    with col3:
        st.metric(
            "Avg. Transaction",
            f"${kpis['average_transaction_value']:,.2f}",
            delta=None,
        )

    with col4:
        st.metric(
            "Total Quantity",
            f"{kpis['total_quantity']:,.0f}",
            delta=None,
        )


def display_charts_section():
    """Display visualizations"""
    if not st.session_state.analyzer:
        return

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Trends",
        "🏆 Top Products",
        "📦 Categories",
        "👥 Sellers",
        "📊 Details",
    ])

    with tab1:
        st.subheader("Sales Trends")
        col1, col2 = st.columns(2)

        with col1:
            monthly = st.session_state.analyzer.sales_by_month()
            if not monthly.empty:
                fig = st.session_state.chart_gen.interactive_line_chart(
                    monthly,
                    'date',
                    'total_sales',
                    'Monthly Sales Trend',
                )
                st.plotly_chart(fig, use_container_width=True)

        with col2:
            daily = st.session_state.analyzer.sales_by_day()
            if not daily.empty:
                fig = st.session_state.chart_gen.interactive_bar_chart(
                    daily.tail(30),
                    'date',
                    'total_sales',
                    'Daily Sales (Last 30 Days)',
                )
                st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Top Products by Sales")
        top_prod = st.session_state.analyzer.top_products(n=10)
        if not top_prod.empty:
            fig = st.session_state.chart_gen.interactive_bar_chart(
                top_prod,
                'product',
                'total_sales',
                'Top 10 Products',
            )
            st.plotly_chart(fig, use_container_width=True)

            st.dataframe(top_prod, use_container_width=True, hide_index=True)

    with tab3:
        st.subheader("Sales by Category")
        cat_sales = st.session_state.analyzer.sales_by_category()
        if not cat_sales.empty:
            col1, col2 = st.columns([2, 1])

            with col1:
                fig = st.session_state.chart_gen.interactive_bar_chart(
                    cat_sales,
                    'category',
                    'total_sales',
                    'Sales by Category',
                )
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                fig = go.Figure(data=[go.Pie(
                    labels=cat_sales['category'],
                    values=cat_sales['total_sales'],
                )])
                fig.update_layout(height=500)
                st.plotly_chart(fig, use_container_width=True)

            st.dataframe(cat_sales, use_container_width=True, hide_index=True)

    with tab4:
        st.subheader("Sales by Seller")
        seller_sales = st.session_state.analyzer.sales_by_seller()
        if not seller_sales.empty:
            fig = st.session_state.chart_gen.interactive_bar_chart(
                seller_sales,
                'seller',
                'total_sales',
                'Sales by Seller',
            )
            st.plotly_chart(fig, use_container_width=True)

            st.dataframe(seller_sales, use_container_width=True, hide_index=True)
        else:
            st.info("No seller information found in data")

    with tab5:
        st.subheader("Detailed Data Analysis")

        col1, col2 = st.columns(2)

        with col1:
            monthly = st.session_state.analyzer.sales_by_month()
            st.markdown("**Monthly Sales**")
            st.dataframe(monthly, use_container_width=True, hide_index=True)

        with col2:
            yearly = st.session_state.analyzer.sales_by_year()
            st.markdown("**Yearly Sales**")
            st.dataframe(yearly, use_container_width=True, hide_index=True)


def display_filters():
    """Display filter controls"""
    if not st.session_state.data is None:
        st.markdown("---")
        with st.expander("🔍 Advanced Filters", expanded=False):
            col1, col2 = st.columns(2)

            with col1:
                st.info("Date range filtering coming soon")

            with col2:
                st.info("Category filtering coming soon")


def main():
    """Main application"""
    initialize_session_state()
    display_header()
    display_sidebar()
    display_kpis()
    display_charts_section()
    display_filters()

    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #999; font-size: 12px;'>
        <p>Sales Analytics Dashboard v1.0 | Built with Python, Pandas, and Streamlit</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
