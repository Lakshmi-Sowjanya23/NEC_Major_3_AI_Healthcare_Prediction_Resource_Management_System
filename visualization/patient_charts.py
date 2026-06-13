"""
visualization/patient_charts.py

Patient data visualisation module for the AI-Powered Healthcare Prediction &
Resource Management System.

Provides Plotly-based chart generators for BMI trends, disease distribution,
and appointment history.  All charts share a consistent dark-themed colour
palette aligned with the project's dashboard aesthetic.

Notes
-----
- Every public function returns a :class:`plotly.graph_objects.Figure` on
  success and ``None`` on failure, so callers can always do a simple
  ``if fig:`` guard before rendering.
- No database I/O or model training occurs in this module.
"""

from __future__ import annotations

import logging

import pandas as pd
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Module-level logger
# ---------------------------------------------------------------------------
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Design system — dark dashboard palette
# ---------------------------------------------------------------------------

# Background / surface colours
_BG_PAPER = "#0f1117"       # outermost chart background
_BG_PLOT = "#1a1d2e"        # inner plot area background
_BG_CARD = "#242738"        # tooltip / legend card

# Accent colours (sequential, perceptually distinct)
_ACCENT_CYAN = "#00d4ff"    # primary line / highlight
_ACCENT_VIOLET = "#7b5ea7"  # secondary series
_ACCENT_TEAL = "#00b894"    # positive / healthy
_ACCENT_CORAL = "#e17055"   # warning / alert
_ACCENT_GOLD = "#fdcb6e"    # neutral accent

# Slice palette for pie charts (cycles automatically)
_PIE_COLORS = [
    "#00d4ff", "#7b5ea7", "#00b894", "#e17055",
    "#fdcb6e", "#6c5ce7", "#fd79a8", "#55efc4",
    "#a29bfe", "#fab1a0",
]

# Grid / axis colours
_GRID_COLOR = "#2d3250"
_AXIS_COLOR = "#4a4f6b"
_TEXT_COLOR = "#c8cde4"
_TEXT_MUTED = "#6b7099"

# ---------------------------------------------------------------------------
# Shared layout factory
# ---------------------------------------------------------------------------

def _base_layout(title: str, xaxis_title: str = "", yaxis_title: str = "") -> dict:
    """Return a Plotly layout dict that enforces the dark dashboard theme.

    Parameters
    ----------
    title : str
        Chart title displayed at the top of the figure.
    xaxis_title : str, optional
        Label for the x-axis.
    yaxis_title : str, optional
        Label for the y-axis.

    Returns
    -------
    dict
        Keyword arguments suitable for :meth:`plotly.graph_objects.Figure.update_layout`.
    """
    return dict(
        title=dict(
            text=title,
            font=dict(size=20, color=_TEXT_COLOR, family="Inter, Arial, sans-serif"),
            x=0.04,
            xanchor="left",
        ),
        paper_bgcolor=_BG_PAPER,
        plot_bgcolor=_BG_PLOT,
        font=dict(color=_TEXT_COLOR, family="Inter, Arial, sans-serif", size=13),
        xaxis=dict(
            title=dict(text=xaxis_title, font=dict(size=13, color=_TEXT_MUTED)),
            gridcolor=_GRID_COLOR,
            linecolor=_AXIS_COLOR,
            tickcolor=_AXIS_COLOR,
            tickfont=dict(color=_TEXT_MUTED),
            showgrid=True,
            zeroline=False,
        ),
        yaxis=dict(
            title=dict(text=yaxis_title, font=dict(size=13, color=_TEXT_MUTED)),
            gridcolor=_GRID_COLOR,
            linecolor=_AXIS_COLOR,
            tickcolor=_AXIS_COLOR,
            tickfont=dict(color=_TEXT_MUTED),
            showgrid=True,
            zeroline=False,
        ),
        legend=dict(
            bgcolor=_BG_CARD,
            bordercolor=_GRID_COLOR,
            borderwidth=1,
            font=dict(color=_TEXT_COLOR, size=12),
        ),
        margin=dict(l=60, r=40, t=70, b=60),
        hoverlabel=dict(
            bgcolor=_BG_CARD,
            bordercolor=_ACCENT_CYAN,
            font=dict(color=_TEXT_COLOR, size=12),
        ),
    )


def _empty_figure(message: str) -> go.Figure:
    """Return a styled placeholder figure that displays *message*.

    Used when a function receives an empty DataFrame so the caller still gets
    a renderable figure rather than ``None``.

    Parameters
    ----------
    message : str
        Human-readable explanation shown in the centre of the chart area.

    Returns
    -------
    plotly.graph_objects.Figure
    """
    fig = go.Figure()
    fig.update_layout(
        **_base_layout(""),
        annotations=[
            dict(
                text=message,
                xref="paper",
                yref="paper",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=16, color=_TEXT_MUTED),
            )
        ],
    )
    return fig


# ---------------------------------------------------------------------------
# Public chart functions
# ---------------------------------------------------------------------------

def plot_bmi_trend(df: pd.DataFrame) -> go.Figure | None:
    """Render a line chart that shows how a patient's BMI changes over time.

    Expected columns
    ----------------
    date : date-like (str, datetime, or pandas Timestamp)
        Observation date for each BMI reading.
    bmi : numeric
        Body-mass-index value recorded on the corresponding date.

    Parameters
    ----------
    df : pandas.DataFrame
        Patient BMI observations.  Rows are sorted by ``date`` before plotting.

    Returns
    -------
    plotly.graph_objects.Figure or None
        A Plotly figure on success, or ``None`` if an unrecoverable error
        occurs during chart construction.  An annotated empty figure is
        returned (not ``None``) when *df* is empty or lacks the required
        columns.

    Examples
    --------
    >>> import pandas as pd
    >>> data = pd.DataFrame({"date": ["2024-01-01", "2024-02-01"], "bmi": [24.5, 25.1]})
    >>> fig = plot_bmi_trend(data)
    >>> fig is not None
    True
    """
    required_cols = {"date", "bmi"}

    try:
        # ── Validate input type ──────────────────────────────────────────────
        if not isinstance(df, pd.DataFrame):
            logger.error("plot_bmi_trend: expected a DataFrame, got %s.", type(df).__name__)
            return None

        # ── Empty / missing-column guard ─────────────────────────────────────
        if df.empty or not required_cols.issubset(df.columns):
            missing = required_cols - set(df.columns)
            reason = "No data available." if df.empty else f"Missing columns: {missing}."
            logger.warning("plot_bmi_trend: %s Returning empty figure.", reason)
            return _empty_figure(f"BMI Trend — {reason}")

        # ── Prepare data ─────────────────────────────────────────────────────
        chart_df = df[["date", "bmi"]].copy()
        chart_df["date"] = pd.to_datetime(chart_df["date"], errors="coerce")
        chart_df.dropna(subset=["date", "bmi"], inplace=True)
        chart_df.sort_values("date", inplace=True)

        if chart_df.empty:
            logger.warning("plot_bmi_trend: all rows dropped after cleaning.")
            return _empty_figure("BMI Trend — No valid data after cleaning.")

        # ── Classify BMI zones for colour-coded hover text ───────────────────
        def _bmi_category(bmi: float) -> str:
            if bmi < 18.5:
                return "Underweight"
            if bmi < 25.0:
                return "Normal weight"
            if bmi < 30.0:
                return "Overweight"
            return "Obese"

        chart_df["category"] = chart_df["bmi"].apply(_bmi_category)

        # ── Build figure ─────────────────────────────────────────────────────
        fig = go.Figure()

        # Primary BMI line
        fig.add_trace(
            go.Scatter(
                x=chart_df["date"],
                y=chart_df["bmi"],
                mode="lines+markers",
                name="BMI",
                line=dict(color=_ACCENT_CYAN, width=2.5, shape="spline", smoothing=0.6),
                marker=dict(
                    color=_ACCENT_CYAN,
                    size=7,
                    line=dict(color=_BG_PLOT, width=1.5),
                ),
                customdata=chart_df[["category"]].values,
                hovertemplate=(
                    "<b>Date:</b> %{x|%d %b %Y}<br>"
                    "<b>BMI:</b> %{y:.2f}<br>"
                    "<b>Category:</b> %{customdata[0]}<extra></extra>"
                ),
            )
        )

        # Reference band: Normal range (18.5 – 24.9)
        fig.add_hrect(
            y0=18.5,
            y1=24.9,
            fillcolor=_ACCENT_TEAL,
            opacity=0.08,
            line_width=0,
            annotation_text="Normal range",
            annotation_font=dict(color=_ACCENT_TEAL, size=11),
            annotation_position="top right",
        )

        # Reference lines
        for level, label, color in [
            (18.5, "Underweight threshold", _ACCENT_GOLD),
            (25.0, "Overweight threshold", _ACCENT_CORAL),
            (30.0, "Obese threshold", "#d63031"),
        ]:
            fig.add_hline(
                y=level,
                line=dict(color=color, width=1, dash="dot"),
                annotation_text=label,
                annotation_font=dict(color=color, size=10),
                annotation_position="right",
            )

        fig.update_layout(
            **_base_layout(
                "BMI Trend Over Time",
                xaxis_title="Date",
                yaxis_title="Body Mass Index (BMI)",
            ),
            showlegend=True,
        )

        logger.info("plot_bmi_trend: chart built successfully (%d points).", len(chart_df))
        return fig

    except Exception as exc:  # noqa: BLE001
        logger.error("plot_bmi_trend: unexpected error — %s", exc)
        return None


def plot_disease_distribution(df: pd.DataFrame) -> go.Figure | None:
    """Render a pie chart showing the count of records per disease category.

    Expected columns
    ----------------
    disease : str
        Disease or diagnosis label for each patient record.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing one row per patient record or diagnosis event.

    Returns
    -------
    plotly.graph_objects.Figure or None
        A Plotly figure on success, or ``None`` if an unrecoverable error
        occurs.  An annotated empty figure is returned when *df* is empty or
        lacks the required column.

    Examples
    --------
    >>> data = pd.DataFrame({"disease": ["Diabetes", "Hypertension", "Diabetes"]})
    >>> fig = plot_disease_distribution(data)
    >>> fig is not None
    True
    """
    required_cols = {"disease"}

    try:
        # ── Validate input type ──────────────────────────────────────────────
        if not isinstance(df, pd.DataFrame):
            logger.error(
                "plot_disease_distribution: expected a DataFrame, got %s.",
                type(df).__name__,
            )
            return None

        # ── Empty / missing-column guard ─────────────────────────────────────
        if df.empty or not required_cols.issubset(df.columns):
            missing = required_cols - set(df.columns)
            reason = "No data available." if df.empty else f"Missing columns: {missing}."
            logger.warning("plot_disease_distribution: %s Returning empty figure.", reason)
            return _empty_figure(f"Disease Distribution — {reason}")

        # ── Prepare data ─────────────────────────────────────────────────────
        counts = (
            df["disease"]
            .dropna()
            .astype(str)
            .str.strip()
            .replace("", pd.NA)
            .dropna()
            .value_counts()
            .reset_index()
        )
        counts.columns = ["disease", "count"]

        if counts.empty:
            logger.warning("plot_disease_distribution: no valid disease values found.")
            return _empty_figure("Disease Distribution — No valid data.")

        # ── Build figure ─────────────────────────────────────────────────────
        fig = go.Figure(
            go.Pie(
                labels=counts["disease"],
                values=counts["count"],
                hole=0.40,                          # donut style
                marker=dict(
                    colors=_PIE_COLORS[: len(counts)],
                    line=dict(color=_BG_PAPER, width=2),
                ),
                textinfo="label+percent",
                textfont=dict(color=_TEXT_COLOR, size=12),
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Patients: %{value}<br>"
                    "Share: %{percent}<extra></extra>"
                ),
                name="Disease",
            )
        )

        # Central annotation inside the donut hole
        fig.add_annotation(
            text=f"<b>{counts['count'].sum():,}</b><br><span style='font-size:11px'>Records</span>",
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
            showarrow=False,
            font=dict(color=_TEXT_COLOR, size=15),
        )

        fig.update_layout(
            **_base_layout("Disease Distribution"),
            showlegend=True,
            legend=dict(
                bgcolor=_BG_CARD,
                bordercolor=_GRID_COLOR,
                borderwidth=1,
                font=dict(color=_TEXT_COLOR, size=12),
                orientation="v",
                x=1.02,
                xanchor="left",
            ),
        )

        logger.info(
            "plot_disease_distribution: chart built — %d categories, %d total records.",
            len(counts),
            counts["count"].sum(),
        )
        return fig

    except Exception as exc:  # noqa: BLE001
        logger.error("plot_disease_distribution: unexpected error — %s", exc)
        return None


def plot_appointment_history(df: pd.DataFrame) -> go.Figure | None:
    """Render a bar chart showing the number of appointments per calendar month.

    Expected columns
    ----------------
    appointment_date : date-like (str, datetime, or pandas Timestamp)
        Date on which each appointment occurred.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing one row per appointment event.

    Returns
    -------
    plotly.graph_objects.Figure or None
        A Plotly figure on success, or ``None`` if an unrecoverable error
        occurs.  An annotated empty figure is returned when *df* is empty or
        lacks the required column.

    Examples
    --------
    >>> data = pd.DataFrame({"appointment_date": ["2024-01-15", "2024-01-22", "2024-02-10"]})
    >>> fig = plot_appointment_history(data)
    >>> fig is not None
    True
    """
    required_cols = {"appointment_date"}

    try:
        # ── Validate input type ──────────────────────────────────────────────
        if not isinstance(df, pd.DataFrame):
            logger.error(
                "plot_appointment_history: expected a DataFrame, got %s.",
                type(df).__name__,
            )
            return None

        # ── Empty / missing-column guard ─────────────────────────────────────
        if df.empty or not required_cols.issubset(df.columns):
            missing = required_cols - set(df.columns)
            reason = "No data available." if df.empty else f"Missing columns: {missing}."
            logger.warning("plot_appointment_history: %s Returning empty figure.", reason)
            return _empty_figure(f"Appointment History — {reason}")

        # ── Prepare data ─────────────────────────────────────────────────────
        chart_df = df[["appointment_date"]].copy()
        chart_df["appointment_date"] = pd.to_datetime(
            chart_df["appointment_date"], errors="coerce"
        )
        chart_df.dropna(subset=["appointment_date"], inplace=True)

        if chart_df.empty:
            logger.warning("plot_appointment_history: all rows dropped after date parsing.")
            return _empty_figure("Appointment History — No valid dates found.")

        # Aggregate by year-month period
        chart_df["month"] = chart_df["appointment_date"].dt.to_period("M")
        monthly = (
            chart_df.groupby("month")
            .size()
            .reset_index(name="count")
        )
        monthly["month_str"] = monthly["month"].astype(str)   # e.g. "2024-01"
        monthly["month_label"] = monthly["month"].dt.strftime("%b %Y")  # e.g. "Jan 2024"
        monthly.sort_values("month", inplace=True)

        # Colour each bar by relative appointment volume
        max_count = monthly["count"].max()
        bar_colors = [
            _ACCENT_CYAN if c == max_count else _ACCENT_VIOLET
            for c in monthly["count"]
        ]

        # ── Build figure ─────────────────────────────────────────────────────
        fig = go.Figure(
            go.Bar(
                x=monthly["month_label"],
                y=monthly["count"],
                name="Appointments",
                marker=dict(
                    color=bar_colors,
                    line=dict(color=_BG_PAPER, width=0.8),
                    opacity=0.90,
                ),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Appointments: <b>%{y}</b><extra></extra>"
                ),
                text=monthly["count"],
                textposition="outside",
                textfont=dict(color=_TEXT_COLOR, size=11),
            )
        )

        # Rolling average overlay (only when there are enough data points)
        if len(monthly) >= 3:
            monthly["rolling_avg"] = (
                monthly["count"].rolling(window=3, min_periods=1).mean()
            )
            fig.add_trace(
                go.Scatter(
                    x=monthly["month_label"],
                    y=monthly["rolling_avg"],
                    mode="lines+markers",
                    name="3-Month Avg",
                    line=dict(color=_ACCENT_GOLD, width=2, dash="dash"),
                    marker=dict(color=_ACCENT_GOLD, size=5),
                    hovertemplate=(
                        "<b>%{x}</b><br>"
                        "3-Month Avg: <b>%{y:.1f}</b><extra></extra>"
                    ),
                )
            )

        fig.update_layout(
            **_base_layout(
                "Appointment History by Month",
                xaxis_title="Month",
                yaxis_title="Number of Appointments",
            ),
            showlegend=True,
            bargap=0.25,
            xaxis=dict(
                tickangle=-35,
                gridcolor=_GRID_COLOR,
                linecolor=_AXIS_COLOR,
                tickcolor=_AXIS_COLOR,
                tickfont=dict(color=_TEXT_MUTED),
            ),
            yaxis=dict(
                rangemode="tozero",
                gridcolor=_GRID_COLOR,
                linecolor=_AXIS_COLOR,
                tickcolor=_AXIS_COLOR,
                tickfont=dict(color=_TEXT_MUTED),
            ),
        )

        logger.info(
            "plot_appointment_history: chart built — %d months, %d total appointments.",
            len(monthly),
            monthly["count"].sum(),
        )
        return fig

    except Exception as exc:  # noqa: BLE001
        logger.error("plot_appointment_history: unexpected error — %s", exc)
        return None