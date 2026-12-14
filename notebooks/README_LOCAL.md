# Local execution (no Google Drive)

The published exploratory notebook is the original Colab workflow. To work locally, use the same official source workbook and the reusable modules in `src/`.

## Windows PowerShell

```powershell
conda env create -f environment.yml
conda activate happiness-data-project
New-Item -ItemType Directory -Force data/raw | Out-Null
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
streamlit run app/streamlit_app.py
```

## macOS / Linux

```bash
conda env create -f environment.yml
conda activate happiness-data-project
mkdir -p data/raw
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
streamlit run app/streamlit_app.py
```

The workbook is downloaded from the official World Happiness Report URL on first run and then reused from disk. No Google Drive mount or Colab-specific package is required. The source dataset is not committed to Git.

To run tests: `python -m pytest`.
