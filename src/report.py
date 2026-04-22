"""Module for generating PDF and Excel reports"""

import pandas as pd
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import io

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate PDF and Excel reports from analysis"""

    def __init__(self, output_dir: str = 'reports'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def generate_pdf_report(
        self,
        filename: str,
        title: str,
        summary: Dict[str, Any],
        dataframes: Dict[str, pd.DataFrame],
    ) -> Path:
        """Generate comprehensive PDF report"""
        output_path = self.output_dir / filename

        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            rightMargin=0.75 * inch,
            leftMargin=0.75 * inch,
            topMargin=0.75 * inch,
            bottomMargin=0.75 * inch,
        )

        elements = []
        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=30,
            alignment=TA_CENTER,
        )

        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1f4788'),
            spaceAfter=12,
            spaceBefore=12,
        )

        elements.append(Paragraph(title, title_style))
        elements.append(Paragraph(
            f"Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            styles['Normal'],
        ))
        elements.append(Spacer(1, 0.5 * inch))

        elements.append(Paragraph("Executive Summary", heading_style))
        kpis = summary.get('kpis', {})
        kpi_data = self._format_kpis(kpis)
        elements.extend(self._create_kpi_table(kpi_data, styles))
        elements.append(Spacer(1, 0.3 * inch))

        for df_name, df in dataframes.items():
            elements.append(PageBreak())
            elements.append(Paragraph(df_name.replace('_', ' ').title(), heading_style))

            table_data = self._dataframe_to_table_data(df)
            table = self._create_styled_table(table_data)

            elements.append(table)
            elements.append(Spacer(1, 0.2 * inch))

        doc.build(elements)
        logger.info(f"PDF report generated: {output_path}")
        return output_path

    def generate_excel_report(
        self,
        filename: str,
        dataframes: Dict[str, pd.DataFrame],
    ) -> Path:
        """Generate Excel report with multiple sheets"""
        output_path = self.output_dir / filename

        with pd.ExcelWriter(str(output_path), engine='openpyxl') as writer:
            for sheet_name, df in dataframes.items():
                df.to_excel(
                    writer,
                    sheet_name=sheet_name[:31],
                    index=False,
                )

                worksheet = writer.sheets[sheet_name[:31]]
                for idx, col in enumerate(df.columns, 1):
                    max_length = max(
                        df[col].astype(str).str.len().max(),
                        len(col),
                    )
                    adjusted_width = min(max_length + 2, 50)
                    worksheet.column_dimensions[chr(64 + idx)].width = adjusted_width

        logger.info(f"Excel report generated: {output_path}")
        return output_path

    def _format_kpis(self, kpis: Dict[str, Any]) -> List[List[str]]:
        """Format KPIs for table"""
        return [
            ["Metric", "Value"],
            ["Total Sales", f"${kpis.get('total_sales', 0):,.2f}"],
            ["Total Transactions", f"{kpis.get('total_transactions', 0):,}"],
            ["Average Transaction Value", f"${kpis.get('average_transaction_value', 0):,.2f}"],
            ["Total Quantity", f"{kpis.get('total_quantity', 0):,.0f}"],
        ]

    def _create_kpi_table(self, data: List[List[str]], styles) -> List:
        """Create KPI table"""
        table = Table(data, colWidths=[3 * inch, 2 * inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))
        return [table]

    def _dataframe_to_table_data(self, df: pd.DataFrame, max_rows: int = 20) -> List[List[str]]:
        """Convert DataFrame to table data"""
        table_data = [list(df.columns)]

        for idx, row in df.head(max_rows).iterrows():
            table_data.append([str(val) for val in row])

        return table_data

    def _create_styled_table(self, data: List[List[str]]) -> Table:
        """Create styled table"""
        col_widths = [1.5 * inch] * len(data[0]) if data else []

        table = Table(data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))
        return table

    def generate_summary_report(self, summary: Dict[str, Any], filename: str = 'summary.txt') -> Path:
        """Generate text summary report"""
        output_path = self.output_dir / filename

        with open(output_path, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("SALES ANALYTICS SUMMARY REPORT\n")
            f.write("=" * 80 + "\n\n")

            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            kpis = summary.get('kpis', {})
            f.write("KEY PERFORMANCE INDICATORS\n")
            f.write("-" * 80 + "\n")
            f.write(f"Total Sales: ${kpis.get('total_sales', 0):,.2f}\n")
            f.write(f"Total Transactions: {kpis.get('total_transactions', 0):,}\n")
            f.write(f"Average Transaction Value: ${kpis.get('average_transaction_value', 0):,.2f}\n")
            f.write(f"Total Quantity: {kpis.get('total_quantity', 0):,.0f}\n\n")

            if 'date_range' in kpis:
                f.write(f"Date Range: {kpis['date_range']['start']} to {kpis['date_range']['end']}\n\n")

            f.write("TOP PRODUCTS\n")
            f.write("-" * 80 + "\n")
            top_products = summary.get('top_products', pd.DataFrame())
            if not top_products.empty:
                f.write(top_products.head(10).to_string(index=False))
            f.write("\n\n")

        logger.info(f"Summary report generated: {output_path}")
        return output_path


if __name__ == "__main__":
    gen = ReportGenerator()

    sample_df = pd.DataFrame({
        'date': pd.date_range('2024-01-01', periods=10),
        'sales': [1000, 1200, 900, 1100, 1300, 1000, 1400, 900, 1100, 1200],
    })

    gen.generate_excel_report('sample.xlsx', {'Sales': sample_df})
