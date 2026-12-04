import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from clean_data import load_data

# Load and clean the data (see clean_data.py)
df = load_data()

# ---------- colors ----------
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"

WIDTH = 72  # width of the menu

TITLE = [
    " ███  █   █ █   █    █████ ████   ███   ████ █   █ █████ █   █  ███ ",
    "█      █ █  ██ ██      █   █   █ █   █ █     █  █    █   ██  █ █    ",
    "█  ██   █   █ █ █      █   ████  █████ █     ███     █   █ █ █ █  ██",
    "█   █   █   █   █      █   █  █  █   █ █     █  █    █   █  ██ █   █",
    " ███    █   █   █      █   █   █ █   █  ████ █   █ █████ █   █  ███ ",
]

#-------functions--------

# shows a numbered list and returns the one the user picks
def pick(col):
    items = sorted(df[col].unique())
    for i, item in enumerate(items):
        print(f"{i+1}. {item}")
    n = int(input("\nselect number: "))

    while not 1 <= n <= len(items):
        print("choose right number!")
        n = int(input("\nselect number: "))

    return items[n - 1]

#section1
# adds new exercises for today or a chosen date and saves them
def add_row():
    date = pd.Timestamp(datetime.now().date())

    check = input("use today's date (y/n)? ")
    if check == "n":
        date = pd.to_datetime(input("enter date (MM/DD/YYYY): "), format="%m/%d/%Y")

    day = date.strftime("%a")
    n = int(input("how many exercises to add? "))

    for i in range(n):
        print(f"\nexercise {i + 1} of {n}")
        wrkt_type = input("input workout exercise: ")
        musc_group = input("input muscle group: ")
        duration = int(input("input workout duration: "))
        total_sets = int(input("input amount of sets: "))
        total_reps = int(input("input amount of reps: "))
        max_weight = float(input("input maximum workout weight: "))
        pr = input("is it a PR (yes/no)? ")
        while pr != "yes" and pr != "no":
            print("wrong input!")
            pr = input("is it a PR (yes/no)? ")
        if pr == "yes":
            pr = 1
        else:
            pr = 0
        rest = int(input("input rest time: "))

        df.loc[len(df)] = [date, day, wrkt_type, musc_group, duration,
                           total_sets, total_reps, max_weight, pr, rest]

    df.to_csv("data/gym_training_cleaned.csv", index=False, date_format="%m/%d/%Y")

    input("enter Enter to continue... ")

#section2

# prints all exercises from one selected day
def show_day():
    date = input("select date (MM/DD/YYYY): ")

    print(df[df["date"] == date])

    input("press Enter to continue... ")

# prints all records of one selected exercise
def show_exercise():
    exercise = pick("workout_type")

    ex = df[df["workout_type"] == exercise]
    print(ex[["date", "total_sets", "total_reps", "max_weight_kg", "personal_record"]].to_string(index=False))

    input("press Enter to continue... ")

# prints all records of one selected muscle group
def show_muscle_group():
    muscle = pick("muscle_group")

    muscle_group = df[df["muscle_group"] == muscle]
    print(muscle_group[["date", "total_sets", "workout_type", "total_reps", "max_weight_kg"]].to_string(index=False))

    input("press Enter to continue... ")

#section3
# line chart of max weight over time for one exercise
def progress():
    exercise = pick("workout_type")

    ex = df[df["workout_type"] == exercise]

    plt.plot(ex["date"], ex["max_weight_kg"], marker="o")
    plt.xlabel("Date")
    plt.ylabel("Max weight (kg)")
    plt.title(f"Progress chart for {exercise}")
    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.show()

# pie chart of time spent on each exercise in one muscle group
def exercise_share():
    muscle = pick("muscle_group")

    selected = df[df["muscle_group"] == muscle]
    exercise_groups = selected.groupby("workout_type")["duration_minutes"].sum()

    plt.pie(exercise_groups, labels=exercise_groups.index)
    plt.title(f"Most time spent for each {muscle} exersice")
    plt.show()


# bar chart of total minutes for each muscle group
def most_trained():
    mins = df.groupby("muscle_group")["duration_minutes"].sum()

    plt.bar(mins.index, mins)
    plt.title("Most trained muscle group")
    plt.grid(alpha=0.3)
    plt.ylabel("minutes")
    plt.xticks(rotation=45)
    plt.show()

#section4

# prints number of personal records for each muscle group
def pr_rate():
    prs = df.groupby("muscle_group")["personal_record"].sum()

    print(prs)
    input("press Enter to continue... ")

# prints average time without rest for one exercise
def rest_total_diff():
    exercise = pick("workout_type")

    ex = df[df["workout_type"] == exercise]

    difference = ex["duration_minutes"].mean() - ex["rest_minutes"].mean()

    print(f"Average difference between rest and total durration for {exercise}: {difference}")
    input("press Enter to continue... ")

# prints average volume (reps x weight) for one muscle group
def total_volume():
    df["volume"] = df["total_reps"] * df["max_weight_kg"]
    muscle = pick("muscle_group")

    muscle_group = df[df["muscle_group"] == muscle]

    print(f"Average wolume for {muscle} is: {muscle_group["volume"].mean():.2f}")
    input("press Enter to continue... ")

    


while True:
    #header
    print("\n" + CYAN + "═" * WIDTH + RESET)
    print()
    for line in TITLE:
        print(BOLD + YELLOW + line.center(WIDTH) + RESET)
    print()
    print(DIM + "track  .  view  .  analyse".center(WIDTH) + RESET)
    print(CYAN + "═" * WIDTH + RESET)

    #section1
    print("\n" + BOLD + GREEN + "  SECTION 1  │  ADD DATA  ".center(WIDTH, "─") + RESET)
    print(f"     {GREEN}[1]{RESET}  Add another row")

    #section2
    print("\n" + BOLD + BLUE + "  SECTION 2  │  VIEW DATA  ".center(WIDTH, "─") + RESET)
    print(f"     {BLUE}[2]{RESET}  Print selected day")
    print(f"     {BLUE}[3]{RESET}  Print selected exercise")
    print(f"     {BLUE}[4]{RESET}  Print selected muscle group")

    #section3
    print("\n" + BOLD + MAGENTA + "  SECTION 3  │  GRAPHS  ".center(WIDTH, "─") + RESET)
    print(f"     {MAGENTA}[5]{RESET}  Weight progress for an exercise")
    print(f"     {MAGENTA}[6]{RESET}  Share of exercises per muscle group")
    print(f"     {MAGENTA}[7]{RESET}  Most trained muscle group")

    #section4
    print("\n" + BOLD + YELLOW + "  SECTION 4  │  STATISTICS  ".center(WIDTH, "─") + RESET)
    print(f"     {YELLOW}[8]{RESET}  Personal record rate per muscle group")
    print(f"     {YELLOW}[9]{RESET}  Rest time vs total time per exercise")
    print(f"     {YELLOW}[10]{RESET} Average training volume per muscle group")

    #exit
    print("\n" + CYAN + "─" * WIDTH + RESET)
    print(f"     {RED}[0]{RESET}  Exit")
    print(CYAN + "─" * WIDTH + RESET)

    choice = int(input(f"\n  {BOLD}Choose an option: {RESET}"))

    match choice:
        case 0:
            break
        case 1:
            add_row()
        case 2:
            show_day()
        case 3:
            show_exercise()
        case 4:
            show_muscle_group()
        case 5:
            progress()
        case 6:
            exercise_share()
        case 7:
            most_trained()
        case 8:
            pr_rate()
        case 9:
            rest_total_diff()
        case 10:
            total_volume()
        case _:
            print("Choose option from the list!")
            input("Press Enter to continue... ")
