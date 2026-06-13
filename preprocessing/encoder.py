"""Reversible categorical feature encoding helpers."""

from collections.abc import Mapping
from typing import Any

import pandas as pd


def encode_features(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict[str, dict[int, Any]]] | None:
    """Factorize categorical columns and return their decoding mappings."""
    try:
        if not isinstance(df, pd.DataFrame) or not df.columns.is_unique:
            return None

        encoded_df = df.copy()
        mappings: dict[str, dict[int, Any]] = {}

        for column in encoded_df.select_dtypes(exclude="number").columns:
            codes, unique_values = pd.factorize(encoded_df[column], sort=False)
            encoded_df[column] = codes
            mappings[column] = {
                code: value for code, value in enumerate(unique_values.tolist())
            }

        return encoded_df, mappings
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def decode_features(
    df: pd.DataFrame, mappings: Mapping[str, Mapping[int, Any]]
) -> pd.DataFrame | None:
    """Decode factorized columns using mappings returned by encode_features."""
    try:
        if not isinstance(df, pd.DataFrame) or not df.columns.is_unique:
            return None
        if not isinstance(mappings, Mapping):
            return None
        if any(column not in df.columns for column in mappings):
            return None

        decoded_df = df.copy()
        for column, mapping in mappings.items():
            if not isinstance(mapping, Mapping):
                return None

            encoded_values = pd.to_numeric(decoded_df[column], errors="coerce")
            invalid_codes = encoded_values.notna() & ~encoded_values.isin(
                [*mapping.keys(), -1]
            )
            if invalid_codes.any():
                return None

            decoded_df[column] = encoded_values.map(mapping)

        return decoded_df
    except (KeyError, TypeError, ValueError, OverflowError):
        return None
