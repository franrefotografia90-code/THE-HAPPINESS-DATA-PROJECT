"""Data access and cleaning utilities for the WHR 2026 dataset."""
from __future__ import annotations

from pathlib import Path
from typing import Final

import pandas as pd
import requests

DATA_URL: Final[str] = "https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx"
SHEET_NAME: Final[str] = "Data for Figure 2.1 (2011–2025)"


def download_dataset(destination: str | Path, timeout: int = 60) -> Path:
    """Download the official workbook, preserving an existing local copy."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        response = requests.get(DATA_URL, timeout=timeout)
        response.raise_for_status()
        path.write_bytes(response.content)
    return path


def load_dataset(path: str | Path, sheet_name: str = SHEET_NAME) -> pd.DataFrame:
    """Load the selected WHR worksheet from an Excel workbook."""
    workbook = Path(path)
    if not workbook.is_file():
        raise FileNotFoundError(f"Dataset not found: {workbook}")
    return pd.read_excel(workbook, sheet_name=sheet_name)


def clean_dataset(data: pd.DataFrame) -> pd.DataFrame:
    """Return a minimally cleaned copy without silently dropping observations.

    This function standardizes column labels, coerces Year to numeric when
    present, and trims country names. It deliberately does not impute values,
    remove outliers, or drop duplicate rows; those decisions remain explicit
    in the analytical workflow.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")
    result = data.copy()
    result.columns = [str(column).strip() for column in result.columns]
    if "Country name" in result.columns:
        result["Country name"] = result["Country name"].astype("string").str.strip()
    if "Year" in result.columns:
        result["Year"] = pd.to_numeric(result["Year"], errors="coerce").astype("Int64")
    return result
