"""Occupancy reports generation module.

This module provides functionality to generate a comprehensive PDF report
detailing bed occupancy statistics for the healthcare system.

Version: Python 3.11.9
"""

from datetime import datetime
import logging
from pathlib import Path
import pandas as pd
from fpdf import FPDF

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def generate_occupancy_report(df: pd.DataFrame, output_path: str) -> bool:
    """Generates a PDF report containing bed occupancy statistics from a DataFrame.

    The report includes a title, generation timestamp, total record summary,
    and a structured data table containing the occupancy statistics.

    Args:
        df (pd.DataFrame): The DataFrame containing occupancy data to report.
        output_path (str): The file system path where the PDF will be saved.

    Returns:
        bool: True if the report was generated successfully, False otherwise.
    """
    try:
        # Input validation
        if df is None:
            logging.error("Provided DataFrame is None.")
            return False

        if not output_path:
            logging.error("Output path cannot be empty.")
            return False

        # Ensure the directory exists
        path_obj = Path(output_path)
        path_obj.parent.mkdir(parents=True, exist_ok=True)

        # Initialize FPDF object (Portrait, millimeters, A4 page size)
        pdf = FPDF(orientation="P", unit="mm", format="A4")
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()

        # Document Header
        pdf.set_font("Helvetica", style="B", size=22)
        pdf.set_text_color(26, 54, 93)  # Deep Navy Blue
        pdf.cell(0, 15, "AI-Powered Healthcare Prediction & Resource Management System", ln=True, align="C")
        
        pdf.set_font("Helvetica", style="B", size=16)
        pdf.set_text_color(45, 55, 72)  # Dark Gray
        pdf.cell(0, 10, "Bed Occupancy Statistics Report", ln=True, align="C")
        pdf.ln(5)

        # Metadata Section
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.set_font("Helvetica", size=10)
        pdf.set_text_color(113, 128, 150)  # Slate Gray
        pdf.cell(0, 6, f"Generated On: {current_time}", ln=True, align="L")
        pdf.cell(0, 6, f"Total Records Processed: {len(df)}", ln=True, align="L")
        pdf.ln(8)

        # Draw a separator line
        pdf.set_draw_color(226, 232, 240)  # Light gray line
        pdf.set_line_width(0.5)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(8)

        # Handle Empty DataFrame Scenario Safely
        if df.empty:
            pdf.set_font("Helvetica", style="I", size=12)
            pdf.set_text_color(229, 62, 62)  # Warning Red
            pdf.cell(0, 10, "No occupancy data available to display.", ln=True, align="C")
            pdf.output(output_path)
            logging.warning(f"Occupancy report generated with empty dataset at {output_path}")
            return True

        # Render Data Table
        # Calculate proportional column widths to fit A4 page (~190mm printable width)
        columns = [str(col) for col in df.columns]
        num_cols = len(columns)
        col_width = 190 / num_cols if num_cols > 0 else 190
        row_height = 8

        # Table Header
        pdf.set_font("Helvetica", style="B", size=10)
        pdf.set_fill_color(49, 130, 206)  # Accent Blue
        pdf.set_text_color(255, 255, 255)  # White text
        pdf.set_draw_color(200, 200, 200)

        for col in columns:
            # Shorten column names if they are excessively long to prevent overlapping
            display_name = col[:20] + ".." if len(col) > 20 else col
            pdf.cell(col_width, row_height, display_name, border=1, align="C", fill=True)
        pdf.ln()

        # Table Rows (with alternating background colors for scannability)
        pdf.set_font("Helvetica", size=9)
        pdf.set_text_color(45, 55, 72)  # Dark Gray
        
        fill_toggle = False
        for _, row in df.iterrows():
            # Determine background color for row alternating striping
            if fill_toggle:
                pdf.set_fill_color(247, 250, 252)  # Off-white
            else:
                pdf.set_fill_color(255, 255, 255)  # Pure White

            for col in df.columns:
                val_str = str(row[col])
                # Truncate strings that exceed cell boundaries safely
                if len(val_str) > 25:
                    val_str = val_str[:22] + "..."
                pdf.cell(col_width, row_height, val_str, border=1, align="C", fill=True)
            
            pdf.ln()
            fill_toggle = not fill_toggle

        # Output PDF document to file system
        pdf.output(output_path)
        logging.info(f"Occupancy report successfully generated at: {output_path}")
        return True

    except Exception as e:
        logging.error(f"Failed to generate occupancy report due to an exception: {str(e)}", exc_info=True)
        return False

