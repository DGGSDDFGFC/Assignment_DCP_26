import pandas as pd

FILE = "data/gym_training.csv"


def load_data(path: str = FILE) -> pd.DataFrame:
    """Load the CSV, clean it and print a short report."""
    df = pd.read_csv(path)

    # 1. types: turn "date" into real dates (pd.to_datetime, errors="coerce")
    #    and number columns into numbers (pd.to_numeric, errors="coerce")

    # 2. text: strip spaces and lowercase workout_type and muscle_group

    # 3. PR: convert yes/no to 1/0

    # 4. missing values: count them (df.isna()) and drop those rows

    # 5. duplicates: count them (df.duplicated()) and drop them

    # 6. impossible values: negative numbers, rest > duration,
    #    sets outside 1-10, PR not 0 or 1 -> count and drop

    # 7. day vs date: check "day" matches the date (.dt.strftime("%a")) and fix it

    # 8. report: print rows loaded and what each step found/removed

    return df


if __name__ == "__main__":
    load_data()
