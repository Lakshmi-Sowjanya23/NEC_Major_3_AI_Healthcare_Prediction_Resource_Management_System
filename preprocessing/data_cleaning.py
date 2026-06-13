"""Data cleaning helpers for healthcare datasets."""

import pandas as pd


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame | None:
    """Return a copy of the DataFrame with duplicate rows removed."""
    try:
        if not isinstance(df, pd.DataFrame):
            return None
        return df.drop_duplicates().reset_index(drop=True)
    except (TypeError, ValueError, KeyError):
        return None


def fill_missing_values(df: pd.DataFrame) -> pd.DataFrame | None:
    """Fill numeric nulls with medians and categorical nulls with modes."""
    try:
        if not isinstance(df, pd.DataFrame):
            return None

        cleaned_df = df.copy()
        numerical_columns = cleaned_df.select_dtypes(include="number").columns
        categorical_columns = cleaned_df.columns.difference(numerical_columns)

        for column in numerical_columns:
            median = cleaned_df[column].median()
            if pd.notna(median):
                cleaned_df[column] = cleaned_df[column].fillna(median)

        for column in categorical_columns:
            mode = cleaned_df[column].mode(dropna=True)
            if not mode.empty:
                cleaned_df[column] = cleaned_df[column].fillna(mode.iloc[0])

        return cleaned_df
    except (TypeError, ValueError, KeyError):
        return None


def clean_data(df: pd.DataFrame) -> pd.DataFrame | None:
    """Remove duplicate rows and fill missing values in a DataFrame."""
    try:
        deduplicated_df = remove_duplicates(df)
        if deduplicated_df is None:
            return None
        return fill_missing_values(deduplicated_df)
    except (TypeError, ValueError, KeyError):
        return None
