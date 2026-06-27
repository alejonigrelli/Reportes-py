# Sales Analytics Dashboard

Professional sales data analysis and visualization platform built with Python. This project demonstrates best practices in data processing, analysis, and reporting.

## Features

### 📂 Data Processing
- **Multi-format support**: CSV and Excel file imports
- **Intelligent cleaning**: Automatic handling of missing values, date standardization, and data normalization
- **Data validation**: Range checks and consistency validation
- **Duplicate removal**: Automatic detection and removal of duplicate records

### 📊 Analysis Capabilities
- **Time-based aggregation**: Daily, monthly, and yearly sales analysis
- **Performance metrics**: Total sales, transaction count, average order value
- **Category analysis**: Sales breakdown by product category
- **Product insights**: Top products by revenue
- **Sales team performance**: Sales by salesperson
- **Trend analysis**: Month-over-month comparisons

### 📈 Visualizations
- **Interactive charts**: Plotly-powered interactive visualizations
- **Multiple chart types**: Line charts, bar charts, pie charts
- **Multi-metric analysis**: Compare multiple metrics simultaneously
- **Custom dashboards**: Filterable, responsive dashboard interface

### 🧾 Reporting
- **PDF reports**: Professional PDF reports with executive summaries
- **Excel exports**: Multi-sheet Excel workbooks with formatted data
- **Text summaries**: Quick-reference text reports
- **Automated generation**: One-click report generation

### 🖥️ Interactive Dashboard
- **Streamlit-based**: Modern, responsive web interface
- **Real-time filtering**: Dynamic data filtering
- **KPI tracking**: Visual KPI metrics
- **Data upload**: Direct file upload capability
- **Export functionality**: Generate reports directly from dashboard

## Project Structure

```
sales-analytics-dashboard/
├── data/
│   └── sample_sales.csv          # Sample dataset
├── src/
│   ├── __init__.py               # Package initialization
│   ├── loader.py                 # Data loading module
│   ├── cleaner.py                # Data cleaning module
│   ├── analyzer.py               # Sales analysis module
│   ├── charts.py                 # Chart generation module
│   ├── report.py                 # Report generation module
│   └── app.py                    # Streamlit dashboard
├── reports/                      # Generated reports directory
├── requirements.txt              # Python dependencies
├── main.py                       # Pipeline execution script
└── README.md                     # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Run the Full Pipeline

Execute the complete data processing and analysis pipeline:

```bash
python main.py
```

This will:
- Load the sample data
- Clean and validate
- Perform comprehensive analysis
- Generate PDF, Excel, and text reports
- Display results in the console

### Option 2: Interactive Dashboard

Launch the interactive Streamlit dashboard:

```bash
streamlit run src/app.py
```

Then:
1. Open your browser to `http://localhost:8501`
2. Use the sidebar to upload your CSV/Excel file
3. Explore interactive visualizations
4. Generate and download reports

### Option 3: Programmatic Usage

Use the modules in your own Python scripts:

```python
from src.loader import DataLoader
from src.cleaner import DataCleaner
from src.analyzer import SalesAnalyzer
from src.charts import ChartGenerator
from src.report import ReportGenerator

# Load data
loader = DataLoader()
data = loader.load('your_data.csv')

# Clean data
cleaner = DataCleaner(data)
clean_data = cleaner.clean_all()

# Analyze
analyzer = SalesAnalyzer(clean_data)
kpis = analyzer.get_kpis()
top_products = analyzer.top_products(n=10)

# Generate charts
chart_gen = ChartGenerator()
fig = chart_gen.interactive_bar_chart(top_products, 'product', 'total_sales', 'Top Products')

# Generate reports
report_gen = ReportGenerator()
summary = analyzer.get_summary()
pdf_path = report_gen.generate_pdf_report('report.pdf', 'Analysis Report', summary, {...})
```

## Module Documentation

### loader.py
Handles data import from various file formats with validation.

**Key Classes:**
- `DataLoader`: Load CSV and Excel files with metadata extraction

**Key Methods:**
- `load()`: Import data file
- `get_info()`: Retrieve data metadata
- `reset()`: Reset to original state

### cleaner.py
Intelligent data cleaning and normalization pipeline.

**Key Classes:**
- `DataCleaner`: Comprehensive data cleaning operations

**Key Methods:**
- `clean_all()`: Execute complete cleaning pipeline
- `remove_duplicates()`: Remove duplicate rows
- `handle_missing_values()`: Fill missing values intelligently
- `standardize_date_columns()`: Convert to datetime format
- `standardize_numeric_columns()`: Convert to numeric types
- `normalize_category()`: Standardize category values
- `get_report()`: Retrieve cleaning operations summary

### analyzer.py
Perform comprehensive sales analysis.

**Key Classes:**
- `SalesAnalyzer`: Sales data analysis engine

**Key Methods:**
- `total_sales()`: Calculate total revenue
- `average_transaction_value()`: Calculate average order value
- `sales_by_day/month/year()`: Time-based aggregation
- `top_products()`: Get top-selling products
- `sales_by_category()`: Category breakdown
- `sales_by_seller()`: Sales team performance
- `month_over_month_comparison()`: Trend analysis
- `get_kpis()`: Retrieve key metrics
- `get_summary()`: Complete analysis summary

### charts.py
Generate interactive and static visualizations.

**Key Classes:**
- `ChartGenerator`: Matplotlib and Plotly chart generation

**Key Methods:**
- `bar_chart()`: Create bar charts
- `line_chart()`: Create line charts
- `pie_chart()`: Create pie charts
- `multi_line_chart()`: Multiple series line charts
- `heatmap_chart()`: Create heatmaps
- `histogram()`: Create histograms
- `interactive_*()`: Plotly interactive versions

### report.py
Generate professional reports in multiple formats.

**Key Classes:**
- `ReportGenerator`: PDF and Excel report generation

**Key Methods:**
- `generate_pdf_report()`: Create PDF reports
- `generate_excel_report()`: Create Excel workbooks
- `generate_summary_report()`: Create text summaries

### app.py
Streamlit-based interactive dashboard.

**Features:**
- File upload interface
- Real-time KPI display
- Interactive chart exploration
- Export functionality
- Responsive design

## Sample Data

A sample dataset (`data/sample_sales.csv`) is included with:
- 40 transactions across 4 months
- 10 different products in 3 categories
- 3 salespersons across different regions
- Realistic sales amounts and quantities

Use this to test the platform before processing your own data.

## Data Requirements

Your input CSV/Excel file should include:
- **Date column**: Order date (any common format)
- **Amount column**: Sale amount (currency values)
- **Quantity column**: Units sold
- **Category column** (optional): Product category
- **Product column** (optional): Product name
- **Seller column** (optional): Salesperson name

Column names are automatically detected based on keywords (case-insensitive).

## Output

Generated reports are saved in the `reports/` directory:

- `sales_report.pdf`: Professional PDF with charts and tables
- `sales_report.xlsx`: Excel workbook with multiple sheets
- `summary.txt`: Quick text summary

## Best Practices Demonstrated

- **Modular architecture**: Single Responsibility Principle
- **Error handling**: Comprehensive try-catch blocks
- **Logging**: Detailed operation logging
- **Type hints**: Full type annotations
- **Documentation**: Docstrings and comments
- **Data validation**: Input validation at module boundaries
- **Scalability**: Efficient pandas operations
- **Security**: No hardcoded credentials
- **Testing-ready**: Modular design supports unit tests

## Performance

- Handles datasets with 100,000+ rows efficiently
- Memory-optimized pandas operations
- Streaming PDF generation
- Responsive dashboard interface

## Troubleshooting

### Issue: "File not found" error
- Ensure the file path is correct
- Use relative paths from the project root

### Issue: Column detection fails
- Verify column names contain keywords: date, amount, quantity, category, product, seller
- Use the custom column mapping in `cleaner.py`

### Issue: Dashboard won't start
- Ensure Streamlit is installed: `pip install streamlit`
- Check port 8501 is available

### Issue: PDF generation fails
- Verify ReportLab is installed: `pip install reportlab`
- Check write permissions in the reports directory

## Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical operations
- **matplotlib**: Static visualization
- **plotly**: Interactive visualization
- **streamlit**: Web dashboard framework
- **openpyxl**: Excel file handling
- **reportlab**: PDF generation
- **python-dateutil**: Date utilities

## Future Enhancements

- [ ] Database integration (SQLite, PostgreSQL)
- [ ] Real-time data ingestion
- [ ] Advanced forecasting models
- [ ] Custom metric definitions
- [ ] User authentication
- [ ] Multi-tenant support
- [ ] API endpoint exposure
- [ ] Advanced filtering and search
- [ ] Comparison period analysis
- [ ] Export to additional formats

## License

Open source - Use freely for educational and commercial purposes.

## Author

Alejo Nigrelli - Sales Analytics Portfolio Project

## Contact & Support

For issues or questions, please refer to the inline documentation in each module.

---

**Built with Python, Pandas, and Streamlit**
