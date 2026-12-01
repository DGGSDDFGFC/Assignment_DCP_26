import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("data/gym_training.csv", parse_dates=["date"], date_format="%m/%d/%Y")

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


while True:
    # ---------- big header ----------
    print("\n" + CYAN + "═" * WIDTH + RESET)
    print()
    for line in TITLE:
        print(BOLD + YELLOW + line.center(WIDTH) + RESET)
    print()
    print(DIM + "track  •  view  •  analyse your workouts".center(WIDTH) + RESET)
    print(CYAN + "═" * WIDTH + RESET)

    # ---------- section 1 ----------
    print("\n" + BOLD + GREEN + "  SECTION 1  │  ADD DATA  ".center(WIDTH, "─") + RESET)
    print(f"     {GREEN}[1]{RESET}  Add another row")

    # ---------- section 2 ----------
    print("\n" + BOLD + BLUE + "  SECTION 2  │  VIEW DATA  ".center(WIDTH, "─") + RESET)
    print(f"     {BLUE}[2]{RESET}  Print selected day")
    print(f"     {BLUE}[3]{RESET}  Print selected exercise")
    print(f"     {BLUE}[4]{RESET}  Print selected muscle group")

    # ---------- section 3 ----------
    print("\n" + BOLD + MAGENTA + "  SECTION 3  │  ANALYSIS  ".center(WIDTH, "─") + RESET)
    print(f"     {MAGENTA}[2]{RESET}  Print selected day")
    print(f"     {MAGENTA}[3]{RESET}  Print selected exercise")
    print(f"     {MAGENTA}[4]{RESET}  Print selected muscle group")

    # ---------- exit ----------
    print("\n" + CYAN + "─" * WIDTH + RESET)
    print(f"     {RED}[0]{RESET}  Exit")
    print(CYAN + "─" * WIDTH + RESET)

    choice = input(f"\n  {BOLD}Choose an option: {RESET}").strip()

    if choice == "0":
        break
