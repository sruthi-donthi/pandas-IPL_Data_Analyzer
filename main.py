from pathlib import Path
import pandas as pd

# Build paths relative to this script's folder so running from any directory works
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "matches.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_data(file_path):
    """Load the CSV dataset into a Pandas DataFrame."""
    return pd.read_csv(file_path)


def get_winning_matches(df):
    """Return a filtered DataFrame containing only winning match records."""
    return df[df["result"] == "W"]


def display_all_matches(df):
    """Feature 1: Display all match records."""
    print("\n--- Feature 1: All Match Records ---")
    print(df)


def total_matches(df):
    """Feature 2: Calculate the total number of match records."""
    total = len(df)
    print("\n--- Feature 2: Total Number of Matches ---")
    print(f"Total match records in dataset: {total}")
    return total


def most_successful_team(df):
    """Feature 3: Find the most successful team based on wins."""
    wins_df = get_winning_matches(df)
    win_counts = wins_df["team"].value_counts()
    top_team = win_counts.idxmax()
    top_wins = win_counts.max()
    print("\n--- Feature 3: Most Successful Team ---")
    print(f"Most successful team: {top_team} ({top_wins} wins)")
    return top_team, top_wins


def top_10_captains(df):
    """Feature 4: Find the top 10 captains with the most wins (adapted for this dataset)."""
    wins_df = get_winning_matches(df)
    top_captains = (
        wins_df["captain"]
        .value_counts()
        .head(10)
        .reset_index(name="wins")
    )
    print("\n--- Feature 4: Top 10 Captains by Wins ---")
    print(top_captains.to_string(index=False))
    return top_captains


def most_frequent_venue(df):
    """Feature 5: Find the most frequently used venue/home ground (adapted for this dataset)."""
    venue_counts = df["venue"].value_counts()
    top_venue = venue_counts.idxmax()
    top_venue_count = venue_counts.max()

    home_grounds = df[df["venue"] == "Home"]["team"].value_counts()
    max_home_matches = home_grounds.max()
    top_home_teams = home_grounds[home_grounds == max_home_matches]

    print("\n--- Feature 5: Most Frequently Used Venue / Home Ground ---")
    print(venue_counts)
    print(f"Most frequent venue value: {top_venue} ({top_venue_count} records)")
    print(f"Top home grounds ({max_home_matches} home matches each):")
    print(top_home_teams)
    return venue_counts, home_grounds


def matches_per_season(df):
    """Feature 6: Calculate matches played in each season."""
    season_counts = (
        df["season"]
        .value_counts()
        .sort_index()
        .reset_index(name="match_records")
    )
    print("\n--- Feature 6: Matches Played in Each Season ---")
    print(season_counts.to_string(index=False))
    return season_counts


def team_wise_wins(df):
    """Feature 7: Calculate team-wise wins."""
    wins_df = get_winning_matches(df)
    team_wins = (
        wins_df.groupby("team")
        .size()
        .reset_index(name="wins")
    )
    print("\n--- Feature 7: Team-Wise Wins ---")
    print(team_wins.to_string(index=False))
    return team_wins


def find_missing_values(df):
    """Feature 8: Find match records with missing values."""
    missing_per_col = df.isnull().sum()
    missing_cols = missing_per_col[missing_per_col > 0]
    missing_rows = df[df.isnull().any(axis=1)]

    # Also check rows missing values other than the completely empty 'notes' column
    cols_except_notes = df.drop(columns=["notes"])
    rows_missing_other = df[cols_except_notes.isnull().any(axis=1)]

    print("\n--- Feature 8: Matches with Missing Values ---")
    print("Missing values by column:")
    print(missing_cols)
    print(f"\nTotal rows with at least one missing value (including 'notes'): {len(missing_rows)}")
    print(f"Rows with missing values excluding 'notes': {len(rows_missing_other)}")
    print("Sample of rows with missing values (first 5):")
    print(rows_missing_other[["date", "team", "opponent", "attendance", "dist"]].head())
    return missing_rows


def clean_data(df):
    """Feature 9: Clean the dataset without modifying the original DataFrame or CSV."""
    cleaned_df = df.copy()

    # Drop 'notes' (100% empty) and 'Unnamed: 0' (exported CSV row index)
    cleaned_df = cleaned_df.drop(columns=["notes", "Unnamed: 0"])

    # Fill missing numeric values with column medians to keep all match records
    cleaned_df["attendance"] = cleaned_df["attendance"].fillna(cleaned_df["attendance"].median())
    cleaned_df["dist"] = cleaned_df["dist"].fillna(cleaned_df["dist"].median())

    # Remove exact duplicate rows if any exist
    cleaned_df = cleaned_df.drop_duplicates()

    remaining_missing = cleaned_df.isnull().sum().sum()
    print("\n--- Feature 9: Data Cleaning ---")
    print(f"Cleaned shape: {cleaned_df.shape}")
    print(f"Remaining missing values: {remaining_missing}")
    return cleaned_df


def sort_teams_by_wins(team_wins):
    """Feature 10: Sort teams based on their wins (highest to lowest)."""
    sorted_wins = team_wins.sort_values(by="wins", ascending=False).reset_index(drop=True)
    print("\n--- Feature 10: Teams Sorted by Wins ---")
    print(sorted_wins.to_string(index=False))
    return sorted_wins


def export_results(cleaned_df, top_captains, season_counts, sorted_wins, output_dir=OUTPUT_DIR):
    """Feature 11: Export analysis results into CSV files."""
    output_dir.mkdir(parents=True, exist_ok=True)

    exports = {
        "cleaned_matches.csv": cleaned_df,
        "top_10_captains.csv": top_captains,
        "matches_per_season.csv": season_counts,
        "team_wins_sorted.csv": sorted_wins,
    }

    print("\n--- Feature 11: Export Analysis Results to CSV ---")
    for filename, data in exports.items():
        file_path = output_dir / filename
        data.to_csv(file_path, index=False)
        print(f"Saved: {file_path}")


def main():
    df = load_data(DATA_PATH)
    display_all_matches(df)
    total_matches(df)
    most_successful_team(df)
    top_captains = top_10_captains(df)
    most_frequent_venue(df)
    season_counts = matches_per_season(df)
    team_wins = team_wise_wins(df)
    find_missing_values(df)
    cleaned_df = clean_data(df)
    sorted_wins = sort_teams_by_wins(team_wins)
    export_results(cleaned_df, top_captains, season_counts, sorted_wins)


if __name__ == "__main__":
    main()
