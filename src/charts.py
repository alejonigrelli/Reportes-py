"""Module for generating visualizations and charts"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.figure import Figure
import plotly.graph_objects as go
import plotly.express as px
from typing import Optional, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChartGenerator:
    """Generate interactive and static charts"""

    def __init__(self, style: str = 'seaborn-v0_8-darkgrid'):
        try:
            plt.style.use(style)
        except:
            plt.style.use('default')
        self.colors = px.colors.qualitative.Set2

    def bar_chart(
        self,
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str,
        figsize: tuple = (12, 6),
    ) -> Figure:
        """Create bar chart"""
        fig, ax = plt.subplots(figsize=figsize)

        data_sorted = data.sort_values(y, ascending=False)
        bars = ax.bar(range(len(data_sorted)), data_sorted[y], color=self.colors[0])

        ax.set_xticks(range(len(data_sorted)))
        ax.set_xticklabels(data_sorted[x], rotation=45, ha='right')
        ax.set_ylabel(y, fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)

        self._add_values_on_bars(ax, bars)
        plt.tight_layout()
        return fig

    def line_chart(
        self,
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str,
        figsize: tuple = (12, 6),
    ) -> Figure:
        """Create line chart"""
        fig, ax = plt.subplots(figsize=figsize)

        ax.plot(data[x], data[y], marker='o', linewidth=2, markersize=6, color=self.colors[1])
        ax.fill_between(range(len(data)), data[y], alpha=0.3, color=self.colors[1])

        ax.set_xlabel(x, fontsize=12)
        ax.set_ylabel(y, fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(alpha=0.3)

        if 'date' in x.lower():
            ax.xaxis.set_major_locator(mdates.MonthLocator())
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
            plt.xticks(rotation=45, ha='right')

        plt.tight_layout()
        return fig

    def pie_chart(
        self,
        data: pd.DataFrame,
        labels: str,
        values: str,
        title: str,
        figsize: tuple = (10, 8),
    ) -> Figure:
        """Create pie chart"""
        fig, ax = plt.subplots(figsize=figsize)

        wedges, texts, autotexts = ax.pie(
            data[values],
            labels=data[labels],
            autopct='%1.1f%%',
            startangle=90,
            colors=self.colors,
        )

        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)

        plt.tight_layout()
        return fig

    def multi_line_chart(
        self,
        data: pd.DataFrame,
        x: str,
        y_columns: List[str],
        title: str,
        figsize: tuple = (12, 6),
    ) -> Figure:
        """Create multi-line chart"""
        fig, ax = plt.subplots(figsize=figsize)

        for i, col in enumerate(y_columns):
            ax.plot(
                data[x],
                data[col],
                marker='o',
                label=col,
                linewidth=2,
                color=self.colors[i % len(self.colors)],
            )

        ax.set_xlabel(x, fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.legend(loc='upper left')
        ax.grid(alpha=0.3)

        plt.tight_layout()
        return fig

    def heatmap_chart(
        self,
        data: pd.DataFrame,
        title: str,
        figsize: tuple = (10, 8),
    ) -> Figure:
        """Create heatmap"""
        fig, ax = plt.subplots(figsize=figsize)

        im = ax.imshow(data.values, cmap='YlOrRd', aspect='auto')

        ax.set_xticks(range(len(data.columns)))
        ax.set_yticks(range(len(data)))
        ax.set_xticklabels(data.columns, rotation=45, ha='right')
        ax.set_yticklabels(data.index)

        plt.colorbar(im, ax=ax)
        ax.set_title(title, fontsize=14, fontweight='bold')

        plt.tight_layout()
        return fig

    def histogram(
        self,
        data: pd.Series,
        title: str,
        bins: int = 30,
        figsize: tuple = (12, 6),
    ) -> Figure:
        """Create histogram"""
        fig, ax = plt.subplots(figsize=figsize)

        ax.hist(data, bins=bins, color=self.colors[0], edgecolor='black', alpha=0.7)

        ax.set_xlabel(data.name, fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)

        plt.tight_layout()
        return fig

    def interactive_bar_chart(
        self,
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str,
    ) -> go.Figure:
        """Create interactive bar chart with Plotly"""
        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=data[x],
            y=data[y],
            marker_color=self.colors[0],
            hovertemplate='<b>%{x}</b><br>%{y:,.2f}<extra></extra>',
        ))

        fig.update_layout(
            title=title,
            xaxis_title=x,
            yaxis_title=y,
            height=500,
            hovermode='x unified',
            template='plotly_white',
        )

        return fig

    def interactive_line_chart(
        self,
        data: pd.DataFrame,
        x: str,
        y: str,
        title: str,
    ) -> go.Figure:
        """Create interactive line chart with Plotly"""
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=data[x],
            y=data[y],
            mode='lines+markers',
            name=y,
            line=dict(color=self.colors[1], width=2),
            hovertemplate='<b>%{x}</b><br>%{y:,.2f}<extra></extra>',
        ))

        fig.update_layout(
            title=title,
            xaxis_title=x,
            yaxis_title=y,
            height=500,
            hovermode='x unified',
            template='plotly_white',
        )

        return fig

    def _add_values_on_bars(self, ax, bars):
        """Add value labels on bar tops"""
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.,
                height,
                f'{height:,.0f}',
                ha='center',
                va='bottom',
                fontsize=9,
            )


if __name__ == "__main__":
    sample_data = pd.DataFrame({
        'date': pd.date_range('2024-01-01', periods=30),
        'sales': np.random.randint(1000, 5000, 30),
        'transactions': np.random.randint(50, 200, 30),
    })

    gen = ChartGenerator()
    fig = gen.line_chart(sample_data, 'date', 'sales', 'Daily Sales')
    plt.show()
