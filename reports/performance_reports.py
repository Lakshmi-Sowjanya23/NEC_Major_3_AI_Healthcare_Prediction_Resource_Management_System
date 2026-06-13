"""Performance reports generation module.

This module handles the automatic generation of doctor performance statistics
reports in PDF format for the resource management system.

Version: Python 3.11.9
"""

from datetime import datetime
import logging
from pathlib import Path
import pandas as pd
from fpdf import FPDF

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def generate_performance_report(df: pd.DataFrame, output_path: str) -> bool:
    """Generates a PDF report containing doctor performance statistics from a DataFrame.

    The report includes a title, generation timestamp, total records processed summary,
    and a clean, structured table displaying the performance metrics.

    Args:
        df (pd.DataFrame): The DataFrame containing doctor performance metrics.
        output_path (str): The file system path where the PDF will be saved.

    Returns:
        bool: True if the report was generated successfully, False otherwise.
    """
    try:
        # Input validations
        if df is None:
            logging.error("Provided DataFrame is None.")
            return False

        if not output_path:
            logging.error("Output path cannot be empty.")
            return False

        # Ensure directory path exists
        path_obj = Path(output_path)
        path_obj.parent.mkdir(parents=True, exist_ok=True)

        # Initialize FPDF object (Portrait, millimeters, A4 page size)
        pdf = FPDF(orientation="P", unit="mm", format="A4")
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()

        # Document Header
        pdf.set_font("Helvetica", style="B", size=22)
        pdf.set_text_color(20, 83, 45)  # Deep Forest Green (Clinical/Performance theme)
        pdf.cell(0, 15, "AI-Powered Healthcare Prediction & Resource Management System", ln=True, align="C")
        
        pdf.set_font("Helvetica", style="B", size=16)
        pdf.set_text_color(45, 55, 72)  # Dark Gray
        pdf.cell(0, 10, "Doctor Performance Statistics Report", ln=True, align="C")
        pdf.ln(5)

        # Metadata Section
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.set_font("Helvetica", size=10)
        pdf.set_text_color(113, 128, 150)  # Slate Gray
        pdf.cell(0, 6, f"Generated On: {current_time}", ln=True, align="L")
        pdf.cell(0, 6, f"Total Records Processed: {len(df)}", ln=True, align="L")
        pdf.ln(8)

        # Draw a visual separator line
        pdf.set_draw_color(226, 232, 240)  # Light gray rule
        pdf.set_line_width(0.5)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(8)

        # Handle Empty DataFrame Scenario Safely
        if df.empty:
            pdf.set_font("Helvetica", style="I", size=12)
            pdf.set_text_color(229, 62, 62)  # Soft Alert Red
            pdf.cell(0, 10, "No performance data available to display.", ln=True, align="C")
            pdf.output(output_path)
            logging.warning(f"Performance report generated with empty dataset at {output_path}")
            return True

        # Render Data Table
        # Calculate dynamic column widths to fill the ~190mm printable text area of an A4 page
        columns = [str(col) for col in df.columns]
        num_cols = len(columns)
        col_width = 190 / num_cols if num_cols > 0 else 190
        row_height = 8

        # Table Header
        pdf.set_font("Helvetica", style="B", size=10)
        pdf.set_fill_color(34, 139, 34)  # Forest Green Theme Accordance
        pdf.set_text_color(255, 255, 255)  # White text
        pdf.set_draw_color(200, 200, 200)

        for col in columns:
            # Safely truncate long header column strings to prevent overlapping layout bugs
            display_name = col[:20] + ".." if len(col) > 20 else col
            pdf.cell(col_width, row_height, display_name, border=1, align="C", fill=True)
        pdf.ln()

        # Table Rows (Using alternating zebra striping for data scannability)
        pdf.set_font("Helvetica", size=9)
        pdf.set_text_color(45, 55, 72)  # Dark Gray
        
        fill_toggle = False
        for _, row in df.iterrows():
            if fill_toggle:
                pdf.set_fill_color(240, 249, 241)  # Soft light green tint
            else:
                pdf.set_fill_color(255, 255, 255)  # Pure White

            for col in df.columns:
                val_str = str(row[col])
                # Ensure long cell strings don't overspill boundaries
                if len(val_str) > 25:
                    val_str = val_str[:22] + "..."
                pdf.cell(col_width, row_height, val_str, border=1, align="C", fill=True)
            
            pdf.ln()
            fill_toggle = not fill_toggle

        # Finalize and write document bytes out to disk
        pdf.output(output_path)
        logging.info(f"Performance report successfully generated at: {output_path}")
        return True

    except Exception as e:
        logging.error(f"Failed to generate performance report due to an exception: {str(e)}", exc_info=True)
        return False