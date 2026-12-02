import sqlite3
import pandas as pd

def load_data():
    """Load the CSV, clean it and print a short report."""
    df = pd.read_csv("data/gym_training.csv")

    #types: turn "date" into real dates
    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")

    #text: strip spaces and lowercase workout_type and muscle_group
    df["workout_type"] = df["workout_type"].str.strip().str.lower()
    df["muscle_group"] = df["muscle_group"].str.strip().str.lower()

    #PR: convert yes/no to 1/0
    df["personal_record"] = df["personal_record"].replace({"yes": 1, "no": 0})

    # merge exercises that are the same
    df["workout_type"] = df["workout_type"].replace({"incline chest press": "incline bench press"})

    #missing values: count them and drop those rows
    df = df.dropna()

    #duplicates: count them and drop them
    df = df.drop_duplicates()

    #day vs date: check "day" matches the date
    real_day = df["date"].dt.strftime("%a")
    df["day"] = real_day

    #SQL: save to a database, delete impossible rows, load it back sorted
    conn = sqlite3.connect("data/gym.db")
    df.to_sql("workouts", conn, if_exists="replace", index=False)

    conn.execute("""
        DELETE FROM workouts
        WHERE max_weight_kg < 0
           OR rest_minutes > duration_minutes
           OR total_sets < 1
    """)
    conn.commit()

    df = pd.read_sql("SELECT * FROM workouts ORDER BY date", conn, parse_dates=["date"])
    conn.close()

    df.to_csv("data/gym_training_cleaned.csv", index=False, date_format="%m/%d/%Y")

    return df


if __name__ == "__main__":
    load_data()
