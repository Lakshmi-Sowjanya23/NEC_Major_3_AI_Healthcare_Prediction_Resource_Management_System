"""
Recovery Reports Module for AI-Powered Healthcare Prediction & Resource Management System

This module provides functionality to generate PDF reports containing recovery statistics
from pandas DataFrames using FPDF library.
"""

from fpdf import FPDF
import pandas as pd
from datetime import datetime
import logging
import os

def generate_recovery_report(df, output_path):
    """
    Generate a PDF report containing recovery statistics.
    
    Args:
        df (pandas.DataFrame): DataFrame containing recovery statistics data
        output_path (str): Path where the PDF report should be saved
        
    Returns:
        bool: True if report generated successfully, False otherwise
        
    Example:
        >>> data = {'Patient_ID': ['P001', 'P002'], 'Recovery_Days': [7, 10]}
        >>> df = pd.DataFrame(data)
        >>> generate_recovery_report(df, 'recovery_report.pdf')
    """
    try:
        # Validate input parameters
        if df is None:
            logging.error("DataFrame is None")
            return False
            
        if output_path is None or not isinstance(output_path, str):
            logging.error("Invalid output_path parameter")
            return False
            
        # Handle empty DataFrame
        if df.empty:
            logging.warning("DataFrame is empty, generating minimal report")
            # Create a minimal report for empty DataFrame
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=20)
            pdf.cell(0, 10, "Recovery Statistics Report", ln=True, align='C')
            pdf.set_font("Arial", size=12)
            pdf.cell(0, 10, "No data available", ln=True, align='C')
            pdf.output(output_path)
            return True
            
        # Create PDF object
        pdf = FPDF()
        pdf.add_page()
        
        # Set title
        pdf.set_font("Arial", 'B', 20)
        pdf.cell(0, 15, "AI-Powered Healthcare: Patient Recovery Statistics Report", ln=True, align='C')
        
        # Add generation date and time
        pdf.set_font("Arial", 'I', 10)
        generation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf.cell(0, 10, f"Report Generated on: {generation_time}", ln=True, align='C')
        
        # Add total records
        pdf.ln(10)
        total_records = len(df)
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, f"Total Records: {total_records}", ln=True)
        
        # Prepare table data
        pdf.ln(10)
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Recovery Statistics:", ln=True)
        
        # Calculate column widths
        if len(df.columns) > 0:
            # Set column widths based on content
            col_width = 190 / len(df.columns)
            
            # Add headers
            for col in df.columns:
                pdf.cell(col_width, 10, str(col), border=1, align='C', ln=False)
            pdf.ln()
            
            # Add data rows
            pdf.set_font("Arial", '', 12)
            for _, row in df.iterrows():
                for col in df.columns:
                    cell_value = str(row[col])
                    # Handle long content by splitting into multiple lines
                    if len(cell_value) > 30:
                        words = cell_value.split()
                        lines = []
                        current_line = []
                        current_length = 0
                        for word in words:
                            if current_length + len(word) + 1 > 28:  # Account for space
                                lines.append(' '.join(current_line))
                                current_line = [word]
                                current_length = len(word)
                            else:
                                current_line.append(word)
                                current_length += len(word) + 1
                        if current_line:
                            lines.append(' '.join(current_line))
                        
                        for line in lines:
                            pdf.cell(col_width, 8, line, border=1, align='L', ln=False)
                    else:
                        pdf.cell(col_width, 8, cell_value, border=1, align='L', ln=False)
                pdf.ln()
        
        # Add recovery summary statistics if numeric columns exist
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            pdf.ln(10)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, "Recovery Summary Statistics:", ln=True)
            pdf.set_font("Arial", '', 11)
            
            for col in numeric_cols:
                pdf.cell(0, 8, f"{col}:", ln=True)
                stats = df[col].describe()
                stats_str = f"Count: {stats['count']:.0f}, Mean: {stats['mean']:.2f}, Std: {stats['std']:.2f}, Min: {stats['min']:.2f}, Max: {stats['max']:.2f}, Median: {stats['50%']:.2f}"
                pdf.set_font("Arial", '', 11)
                pdf.multi_cell(0, 8, stats_str)
        
        # Save the PDF
        pdf.output(output_path)
        logging.info(f"Recovery report successfully generated: {output_path}")
        return True
        
    except Exception as e:
        logging.error(f"Error generating recovery report: {str(e)}")
        return False
