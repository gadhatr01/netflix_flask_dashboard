import pandas as pd
from pathlib import Path
path = Path(r'c:/Users/LAB-USER-01/Documents/Project/partpdf_1782719072842_partpdf_1772778998739_partpdf_1763620928546_netflix_titles.xlsx')
xl = pd.ExcelFile(path)
print(xl.sheet_names)
for sheet in xl.sheet_names:
    df = pd.read_excel(path, sheet_name=sheet)
    print(f'\nSHEET: {sheet}')
    print(df.head(2).to_string())
    print('columns:', list(df.columns))
    print('shape:', df.shape)
