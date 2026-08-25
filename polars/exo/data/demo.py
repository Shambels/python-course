import polars as pl
import polars.selectors as cs
from pathlib import Path
Path(__file__)
df = pl.scan_parquet(Path(__file__).parent / 'NYPD_cleaned.parquet')
print(df.collect())