"""Plotly chart utilities for admin dashboards in the AI-Powered Healthcare
Prediction & Resource Management System.

This module provides production-ready helper functions for visualizing
bed occupancy, resource usage, and doctor performance using Plotly with a
consistent dark theme.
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
BORDER_COLOR = "#1F2937"
BAR_BLUE = "#60A5FA"
BAR_GREEN = "#34D399"
BAR_PURPLE = "#A78BFA"
PIE_COLORS = ["#34D399", "#60A5FA", "#FBBF24", "#F87171", "#A78BFA", "#22D3EE"]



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
    )
    return fig



def _prepare_dataframe(df: pd.DataFrame, label_col: str, value_col: str) -> Optional[pd.DataFrame]:
    """Validate and clean chart input data.

    Args:
        df: Source DataFrame.
        label_col: Name of the categorical label column.
        value_col: Name of the numeric value column.

    Returns:
        A cleaned DataFrame ready for plotting, or None on failure.
    """
    if not _is_valid_dataframe(df):
        logger.warning("Received an empty or invalid DataFrame.")
        return None

    required_columns = {label_col, value_col}
    if not required_columns.issubset(df.columns):
        logger.error("Missing required columns. Expected columns: %s", required_columns)
        return None

    chart_df = df[[label_col, value_col]].copy()
    chart_df = chart_df.dropna(subset=[label_col, value_col])
    if chart_df.empty:
        logger.warning("No valid rows available after dropping missing values.")
        return None

    chart_df[value_col] = pd.to_numeric(chart_df[value_col], errors="coerce")
    chart_df = chart_df.dropna(subset=[value_col])
    if chart_df.empty:
        logger.error("Numeric conversion failed for the value column: %s", value_col)
        return None

    return chart_df



def plot_bed_occupancy(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed bar chart for bed occupancy by bed type.

    Expected input columns:
        - bed_type
        - occupancy

    Args:
        df: DataFrame containing bed occupancy details.

    Returns:
        A Plotly bar chart figure on success, otherwise None.
    """
    try:
        chart_df = _prepare_dataframe(df, "bed_type", "occupancy")
        if chart_df is None:
            return None

        fig = px.bar(
            chart_df,
            x="bed_type",
            y="occupancy",
            color="bed_type",
            title="Bed Occupancy by Bed Type",
            color_discrete_sequence=px.colors.qualitative.Plotly,
        )

        fig.update_traces(
            marker_line_color=BORDER_COLOR,
            marker_line_width=1.2,
            hovertemplate="Bed Type: %{x}<br>Occupancy: %{y}<extra></extra>",
            showlegend=True,
        )
        fig.update_xaxes(title_text="Bed Type", showgrid=False)
        fig.update_yaxes(title_text="Occupancy", showgrid=True, gridcolor=GRID_COLOR)

        return _apply_dark_layout(fig, "Bed Occupancy by Bed Type", "Bed Type")
    except Exception as exc:
        logger.exception("Failed to create bed occupancy chart: %s", exc)
        return None



def plot_resource_usage(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed pie chart for resource usage distribution.

    Expected input columns:
        - resource
        - usage

    Args:
        df: DataFrame containing resource usage information.

    Returns:
        A Plotly pie chart figure on success, otherwise None.
    """
    try:
        chart_df = _prepare_dataframe(df, "resource", "usage")
        if chart_df is None:
            return None

        positive_values = chart_df[chart_df["usage"] > 0].copy()
        if positive_values.empty:
            logger.error("Resource usage must contain at least one positive value.")
            return None

        fig = px.pie(
            positive_values,
            names="resource",
            values="usage",
            title="Resource Usage Distribution",
            color="resource",
            color_discrete_sequence=PIE_COLORS,
        )

        fig.update_traces(
            textinfo="percent+label",
            hovertemplate="Resource: %{label}<br>Usage: %{value}<br>Share: %{percent}<extra></extra>",
            marker={"line": {"color": PAPER_BACKGROUND, "width": 2}},
            showlegend=True,
        )

        return _apply_dark_layout(fig, "Resource Usage Distribution", "Resource")
    except Exception as exc:
        logger.exception("Failed to create resource usage chart: %s", exc)
        return None



def plot_doctor_performance(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed bar chart for doctor performance.

    Expected input columns:
        - doctor_name
        - patients_treated

    Args:
        df: DataFrame containing doctor performance metrics.

    Returns:
        A Plotly bar chart figure on success, otherwise None.
    """
    try:
        chart_df = _prepare_dataframe(df, "doctor_name", "patients_treated")
        if chart_df is None:
            return None

        fig = px.bar(
            chart_df,
            x="doctor_name",
            y="patients_treated",
            color="doctor_name",
            title="Doctor Performance by Patients Treated",
            color_discrete_sequence=px.colors.qualitative.Dark24,
        )

        fig.update_traces(
            marker_line_color=BORDER_COLOR,
            marker_line_width=1.2,
            hovertemplate="Doctor: %{x}<br>Patients Treated: %{y}<extra></extra>",
            showlegend=True,
        )
        fig.update_xaxes(title_text="Doctor Name", showgrid=False)
        fig.update_yaxes(title_text="Patients Treated", showgrid=True, gridcolor=GRID_COLOR)

        return _apply_dark_layout(fig, "Doctor Performance by Patients Treated", "Doctor Name")
    except Exception as exc:
        logger.exception("Failed to create doctor performance chart: %s", exc)
        return None