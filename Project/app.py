from pathlib import Path

import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

DATA_PATH = Path(__file__).parent / "data" / "cleaned_master.csv"


@app.route("/")
def index():
    if not DATA_PATH.exists():
        return "CSV file not found. Please run the notebook to generate data/cleaned_master.csv.", 500
    df = pd.read_csv(DATA_PATH)

    # Get optional filter from query string (All / Movie / TV Show)
    content_type = request.args.get('content_type', 'All')
    if content_type and content_type != 'All':
        # filter case-insensitively and handle missing values
        df_filtered = df[df['type'].fillna('').str.lower() == content_type.lower()]
    else:
        df_filtered = df

    top_directors = df_filtered["director"].fillna("Unknown").value_counts().head(10)
    top_countries = df_filtered["country"].fillna("Unknown").value_counts().head(10)
    top_types = df_filtered["type"].fillna("Unknown").value_counts().head(10)

    return render_template(
        "index.html",
        top_directors=list(top_directors.items()),
        top_countries=list(top_countries.items()),
        top_types=list(top_types.items()),
        content_type=content_type,
    )


if __name__ == "__main__":
    app.run(debug=True)
