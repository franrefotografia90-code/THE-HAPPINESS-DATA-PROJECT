import pandas as pd
import pytest

from src.data import clean_dataset
from src.modeling import correlation_table


def test_clean_dataset_preserves_rows_and_trims_country_names():
    source = pd.DataFrame({" Country name ": [" Finland ", " Denmark "], "Year": [2025, 2024]})
    cleaned = clean_dataset(source)
    assert len(cleaned) == 2
    assert cleaned.loc[0, "Country name"] == "Finland"
    assert str(cleaned["Year"].dtype) == "Int64"


def test_clean_dataset_rejects_non_dataframe():
    with pytest.raises(TypeError):
        clean_dataset([1, 2, 3])


def test_correlation_table_returns_pairwise_sample_size():
    frame = pd.DataFrame({"Life evaluation (3-year average)": [1, 2, 3, 4],
                          "Explained by: Social support": [2, 4, 6, None]})
    result = correlation_table(frame, predictors=["Explained by: Social support"])
    assert result.loc[0, "n"] == 3
    assert result.loc[0, "pearson_r"] == pytest.approx(1.0)
