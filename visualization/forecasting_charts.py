"""Plotly chart utilities for forecasting dashboards in the AI-Powered
Healthcare Prediction & Resource Management System.

This module provides production-ready helper functions for visualizing
bed and resource forecasts using Plotly with a consistent dark theme.
"""

from __future__ import annotations

import logging
from typing import Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


logger = logging.getLogger(__name__)

DARK_TEMPLATE = "plotly_dark"
PAPER_BACKGROUND = "#0B1120"
PLOT_BACKGROUND = "#111827"
GRID_COLOR = "#334155"
TEXT_COLOR = "#E5E7EB"
LINE_BLUE = "#60A5FA"
LINE_GREEN = "#34D399"
MARKER_BLUE = "#93C5FD"
MARKER_GREEN = "#6EE7B7"



def _is_valid_dataframe(df: pd.DataFrame) -> bool:
    """Check whether the provided object is a non-empty pandas DataFrame.

    Args:
        df: Object expected to be a pandas DataFrame.

    Returns:
        True if df is a non-empty DataFrame, otherwise False.
    """
    return isinstance(df, pd.DataFrame) and not df.empty



def _apply_dark_layout(fig: go.Figure, title: str, legend_title: str) -> go.Figure:
    """Apply a consistent dark theme layout to a Plotly figure.

    Args:
        fig: Plotly figure to style.
        title: Title text for the chart.
        legend_title: Title text for the legend.

    Returns:
        The styled Plotly figure.
    """
    fig.update_layout(
        template=DARK_TEMPLATE,
        title={"text": title, "x": 0.5, "xanchor": "center"},
        paper_bgcolor=PAPER_BACKGROUND,
        plot_bgcolor=PLOT_BACKGROUND,
        font={"color": TEXT_COLOR},
        title_font={"size": 20, "color": TEXT_COLOR},
        legend={
            "title": {"text": legend_title, "font": {"color": TEXT_COLOR}},
            "font": {"color": TEXT_COLOR},
            "bgcolor": "rgba(0,0,0,0)",
        },
        margin={"l": 50, "r": 40, "t": 70, "b": 50},
        hovermode="x unified",
    )
    return fig



def _prepare_forecast_dataframe(df: pd.DataFrame, date_col: str, value_col: str) -> Optional[pd.DataFrame]:
    """Validate and clean forecasting input data.

    Args:
        df: Source DataFrame.
        date_col: Name of the date column.
        value_col: Name of the numeric forecast column.

    Returns:
        A cleaned DataFrame ready for plotting, or None on failure.
    """
    if not _is_valid_dataframe(df):
        logger.warning("Received an empty or invalid DataFrame.")
        return None

    required_columns = {date_col, value_col}
    if not required_columns.issubset(df.columns):
        logger.error("Missing required columns. Expected columns: %s", required_columns)
        return None

    chart_df = df[[date_col, value_col]].copy()
    chart_df = chart_df.dropna(subset=[date_col, value_col])
    if chart_df.empty:
        logger.warning("No valid rows available after dropping missing values.")
        return None

    chart_df[date_col] = pd.to_datetime(chart_df[date_col], errors="coerce")
    chart_df[value_col] = pd.to_numeric(chart_df[value_col], errors="coerce")
    chart_df = chart_df.dropna(subset=[date_col, value_col])
    if chart_df.empty:
        logger.error("Date or numeric conversion failed for forecast data.")
        return None

    chart_df = chart_df.sort_values(by=date_col)
    return chart_df



def plot_bed_forecast(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed line chart for predicted bed requirements over time.

    Expected input columns:
        - date
        - predicted_beds

    Args:
        df: DataFrame containing bed forecast information.

    Returns:
        A Plotly line chart figure on success, otherwise None.
    """
    try:
        chart_df = _prepare_forecast_dataframe(df, "date", "predicted_beds")
        if chart_df is None:
            return None

        fig = px.line(
            chart_df,
            x="date",
            y="predicted_beds",
            title="Predicted Bed Requirements Over Time",
            markers=True,
        )

        fig.update_traces(
            name="Predicted Beds",
            line={"color": LINE_BLUE, "width": 3},
            marker={"color": MARKER_BLUE, "size": 8},
            hovertemplate="Date: %{x|%Y-%m-%d}<br>Predicted Beds: %{y}<extra></extra>",
            showlegend=True,
        )
        fig.update_xaxes(title_text="Date", showgrid=False)
        fig.update_yaxes(title_text="Predicted Beds", showgrid=True, gridcolor=GRID_COLOR)

        return _apply_dark_layout(fig, "Predicted Bed Requirements Over Time", "Forecast")
    except Exception as exc:
        logger.exception("Failed to create bed forecast chart: %s", exc)
        return None



def plot_resource_forecast(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed line chart for predicted resource requirements over time.

    Expected input columns:
        - date
        - predicted_resources

    Args:
        df: DataFrame containing resource forecast information.

    Returns:
        A Plotly line chart figure on success, otherwise None.
    """
    try:
        chart_df = _prepare_forecast_dataframe(df, "date", "predicted_resources")
        if chart_df is None:
            return None

        fig = px.line(
            chart_df,
            x="date",
            y="predicted_resources",
            title="Predicted Resource Requirements Over Time",
            markers=True,
        )

        fig.update_traces(
            name="Predicted Resources",
            line={"color": LINE_GREEN, "width": 3},
            marker={"color": MARKER_GREEN, "size": 8},
            hovertemplate="Date: %{x|%Y-%m-%d}<br>Predicted Resources: %{y}<extra></extra>",
            showlegend=True,
        )
        fig.update_xaxes(title_text="Date", showgrid=False)
        fig.update_yaxes(title_text="Predicted Resources", showgrid=True, gridcolor=GRID_COLOR)

        return _apply_dark_layout(fig, "Predicted Resource Requirements Over Time", "Forecast")
    except Exception as exc:
        logger.exception("Failed to create resource forecast chart: %s", exc)
        return None