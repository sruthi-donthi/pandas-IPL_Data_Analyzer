# IPL Data Analyzer (Adapted for Premier League `matches.csv`)

A beginner-friendly Python and Pandas data analysis project that loads match data from `data/matches.csv`, cleans missing values, computes team/season/player statistics, and exports clean summary CSV files.

> **Dataset Note:** Although the project is named **IPL Data Analyzer**, the provided `data/matches.csv` file contains **English Premier League football match records** (seasons `2021` and `2022`, `1,389` rows, `28` columns). Instead of assuming IPL column names, every feature uses the actual columns in `matches.csv` (for example, `captain` for player analysis and `venue` / `Home` ground counts for venue analysis).

---

## Project Objectives

- Practice loading, inspecting, filtering, grouping, sorting, and cleaning real CSV data with **Pandas**.
- Keep the original dataset (`data/matches.csv`) completely untouched and write all exported results to a separate `output/` folder.
- Structure a clean, readable Python project ready for version control and GitHub.

---

## Folder Structure

```text
IPL-Data-Analyzer/
│
├── data/
│   └── matches.csv              # Original CSV dataset (untouched)
│
├── output/                      # Created automatically when running main.py
│   ├── cleaned_matches.csv
│   ├── matches_per_season.csv
│   ├── team_wins_sorted.csv
│   └── top_10_captains.csv
│
├── main.py                      # Main Python analysis script (Features 1–11)
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

---

## Features Implemented

1. **Display all match records** (`pd.read_csv`, `print(df)`)
2. **Calculate total number of match records** (`len(df)` → `1,389` records)
3. **Find the most successful team based on wins** (`df[df["result"] == "W"]`, `.value_counts()`, `.idxmax()`, `.max()` → `Manchester City`, `52` wins)
4. **Find the top 10 captains with the most wins** *(adapted from Player of the Match)* (`.value_counts().head(10)`)
5. **Find the most frequently used venue / home ground** *(adapted for `Home`/`Away` venue column)* (`.value_counts()`)
6. **Calculate matches played in each season** (`.value_counts().sort_index()`)
7. **Calculate team-wise wins** (`.groupby("team").size()`)
8. **Find matches with missing values** (`.isnull().sum()`, `.isnull().any(axis=1)`)
9. **Perform data cleaning** (`.copy()`, `.drop()`, `.fillna()` with `.median()`, `.drop_duplicates()`)
10. **Sort teams based on their wins** (`.sort_values(by="wins", ascending=False)`)
11. **Export analysis results into CSV files** (`.to_csv(..., index=False)`)

---

## Technologies Used

- **Python 3**
- **Pandas** (`2.3.3` tested)
- **CSV Dataset** (`data/matches.csv`)

---

## How to Run the Project

1. **Navigate to the project folder:**
   ```bash
   cd IPL-Data-Analyzer
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the analyzer:**
   ```bash
   python3 main.py
   ```
   You can also run it from the parent folder using `python3 IPL-Data-Analyzer/main.py` — paths are resolved relative to `main.py` using `pathlib.Path`.

5. **Check exported results:**
   Look inside `IPL-Data-Analyzer/output/` for the generated CSV files.

---

## How to Push This Project to GitHub

1. **Create a new empty repository on GitHub** (do not initialize it with a README if you already have one locally).

2. **Initialize Git inside `IPL-Data-Analyzer/`:**
   ```bash
   cd IPL-Data-Analyzer
   git init
   ```

3. **(Optional) Add a `.gitignore` file** if you do not want to upload virtual environments or generated `output/` files:
   ```text
   venv/
   __pycache__/
   output/
   ```

4. **Stage and commit all project files:**
   ```bash
   git add .
   git commit -m "Initial commit: IPL Data Analyzer using Pandas"
   ```

5. **Rename the default branch to `main`, connect your GitHub remote, and push:**
   ```bash
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo-name>.git
   git push -u origin main
   ```
