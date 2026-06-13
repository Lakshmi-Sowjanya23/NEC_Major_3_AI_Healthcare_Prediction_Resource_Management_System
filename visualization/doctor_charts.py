"""Plotly chart utilities for doctor and patient analytics.

This module provides production-ready chart helpers for visualizing
patient counts and recovery statistics using Plotly with a dark theme.
"""

from __future__ import annotations

import logging
from typing import Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


logger = logging.getLogger(__name__)

DARK_TEMPLATE = "plotly_dark"
DARK_BACKGROUND = "#111827"
PAPER_BACKGROUND = "#0B1120"
GRID_COLOR = "#334155"
TEXT_COLOR = "#E5E7EB"
ACCENT_BLUE = "#60A5FA"
ACCENT_GREEN = "#34D399"
ACCENT_RED = "#F87171"
ACCENT_YELLOW = "#FBBF24"
ACCENT_PURPLE = "#A78BFA"



def _is_valid_dataframe(df: pd.DataFrame) -> bool:
    """Validate that the input is a non-empty pandas DataFrame.

    Args:
        df: Input object expected to be a pandas DataFrame.

    Returns:
        True if the input is a non-empty DataFrame, otherwise False.
    """
    return isinstance(df, pd.DataFrame) and not df.empty



def _apply_dark_layout(fig: go.Figure, title: str) -> go.Figure:
    """Apply consistent dark theme styling to a Plotly figure.

    Args:
        fig: Plotly figure to style.
        title: Chart title text.

    Returns:
        The styled Plotly figure.
    """
    fig.update_layout(
        template=DARK_TEMPLATE,
        title=title,
        paper_bgcolor=PAPER_BACKGROUND,
        plot_bgcolor=DARK_BACKGROUND,
        font={"color": TEXT_COLOR},
        title_font={"color": TEXT_COLOR, "size": 20},
        legend={"font": {"color": TEXT_COLOR}},
        margin={"l": 40, "r": 40, "t": 60, "b": 40},
    )
    return fig



def plot_patient_count(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed bar chart showing patient counts by category.

    The function expects a DataFrame with at least two columns: one
    categorical column and one numeric column representing patient counts.
    The first column is used as the x-axis and the second column as the y-axis.

    Args:
        df: A pandas DataFrame containing patient count data.

    Returns:
        A Plotly bar chart figure when successful, otherwise None.
    """
    try:
        if not _is_valid_dataframe(df):
            logger.warning("plot_patient_count received an empty or invalid DataFrame.")
            return None

        if df.shape[1] < 2:
            logger.error("plot_patient_count requires at least two columns.")
            return None

        chart_df = df.iloc[:, :2].copy()
        x_col, y_col = chart_df.columns[0], chart_df.columns[1]

        if chart_df[y_col].isna().all():
            logger.error("Patient count column contains only missing values.")
            return None

        chart_df = chart_df.dropna(subset=[x_col, y_col])
        if chart_df.empty:
            logger.warning("No valid rows available after dropping missing values.")
            return None

        chart_df[y_col] = pd.to_numeric(chart_df[y_col], errors="coerce")
        chart_df = chart_df.dropna(subset=[y_col])
        if chart_df.empty:
            logger.error("Patient count values could not be converted to numeric data.")
            return None

        fig = px.bar(
            chart_df,
            x=x_col,
            y=y_col,
            title="Patient Count",
            color_discrete_sequence=[ACCENT_BLUE],
        )

        fig.update_traces(
            marker_line_color="#93C5FD",
            marker_line_width=1.2,
            hovertemplate=f"{x_col}: %{{x}}<br>{y_col}: %{{y}}<extra></extra>",
        )
        fig.update_xaxes(showgrid=False, title_text=x_col)
        fig.update_yaxes(showgrid=True, gridcolor=GRID_COLOR, title_text=y_col)

        return _apply_dark_layout(fig, "Patient Count")
    except Exception as exc:
        logger.exception("Failed to create patient count chart: %s", exc)
        return None



def plot_recovery_statistics(df: pd.DataFrame) -> Optional[go.Figure]:
    """Create a dark-themed pie chart for recovery statistics.

    The function expects a DataFrame with at least two columns: one
    categorical column containing labels and one numeric column containing
    recovery totals or percentages. The first column is used for slice labels
    and the second column for slice values.

    Args:
        df: A pandas DataFrame containing recovery statistics data.

    Returns:
        A Plotly pie chart figure when successful, otherwise None.
    """
    try:
        if not _is_valid_dataframe(df):
            logger.warning("plot_recovery_statistics received an empty or invalid DataFrame.")
            return None

        if df.shape[1] < 2:
            logger.error("plot_recovery_statistics requires at least two columns.")
            return None

        chart_df = df.iloc[:, :2].copy()
        label_col, value_col = chart_df.columns[0], chart_df.columns[1]

        chart_df = chart_df.dropna(subset=[label_col, value_col])
        if chart_df.empty:
            logger.warning("No valid recovery rows available after dropping missing values.")
            return None

        chart_df[value_col] = pd.to_numeric(chart_df[value_col], errors="coerce")
        chart_df = chart_df.dropna(subset=[value_col])
        if chart_df.empty:
            logger.error("Recovery statistic values could not be converted to numeric data.")
            return None

        if (chart_df[value_col] <= 0).all():
            logger.error("Recovery statistic values must contain at least one positive number.")
            return None

        fig = px.pie(
            chart_df,
            names=label_col,
            values=value_col,
            title="Recovery Statistics",
            color_discrete_sequence=[
                ACCENT_GREEN,
                ACCENT_BLUE,
                ACCENT_YELLOW,
                ACCENT_RED,
                ACCENT_PURPLE,
            ],
        )

        fig.update_traces(
            textinfo="percent+label",
            hovertemplate=f"{label_col}: %{{label}}<br>{value_col}: %{{value}}<br>Share: %{{percent}}<extra></extra>",
            marker={"line": {"color": PAPER_BACKGROUND, "width": 2}},
        )

        return _apply_dark_layout(fig, "Recovery Statistics")
    except Exception as exc:
        logger.exception("Failed to create recovery statistics chart: %s", exc)
        return None
