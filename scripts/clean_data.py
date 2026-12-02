import pandas as pd

def load_data():
    """Load the CSV, clean it and print a short report."""
    df = pd.read_csv("data/gym_training.csv")

    # 1. types: turn "date" into real dates (pd.to_datetime, errors="coerce")
    #    and number columns into numbers (pd.to_numeric, errors="coerce")
    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")

    # 2. text: strip spaces and lowercase workout_type and muscle_group
    df["workout_type"] = df["workout_type"].str.strip().str.lower()
    df["muscle_group"] = df["muscle_group"].str.strip().str.lower()

    # 3. PR: convert yes/no to 1/0
    df["personal_record"] = df["personal_record"].replace({"yes": 1, "no": 0})

    # 4. missing values: count them (df.isna()) and drop those rows
    df = df.dropna()

    # 5. duplicates: count them (df.duplicated()) and drop them
    df = df.drop_duplicates()

    # 6. day vs date: check "day" matches the date (.dt.strftime("%a")) and fix it
    real_day = df["date"].dt.strftime("%a")
    df["day"] = real_day

    df.to_csv("data/gym_training_cleaned.csv", index=False, date_format="%m/%d/%Y")

    return df


if __name__ == "__main__":
    load_data()
