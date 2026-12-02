# Data Centric Programming Assignment 2026

- [Assignment Brief](dataset_assignment.md)

# Questions

1. Am I getting stronger over time?
2. Which muscle group do I train the most?
3. How much of my workout time is rest?

# Data Dictionary

The data is in `data/gym_training.csv`. One row = one exercise in one workout.

| Column | Type | Unit | Description | Example |
|---|---|---|---|---|
| `date` | date | MM/DD/YYYY | Day of the workout | 10/21/2026 |
| `day` | text | – | Short weekday name | Wed |
| `workout_type` | text | – | Name of the exercise | leg press |
| `muscle_group` | text | – | Main muscle group trained | legs |
| `duration_minutes` | integer | minutes | Total time on the exercise, including rest | 15 |
| `total_sets` | integer | sets | Number of working sets | 3 |
| `total_reps` | integer | reps | Reps in all sets together | 36 |
| `max_weight_kg` | decimal | kg | Heaviest weight used | 73.0 |
| `personal_record` | yes / no | – | Was it my best weight so far? | no |
| `rest_minutes` | integer | minutes | Total rest between sets | 10 |

**Measurement rules**
- `total_reps` is the sum of all sets (3 × 12 = 36).
- `max_weight_kg` is the heaviest set, not the average.
- Dead hang has no weight, so it is recorded as 0 kg.

# Description of the project

I recorded my own gym training.
After each workout I wrote down every exercise I did.

- **18 training days**, 21 Oct – 13 Nov 2026
- Weekdays only
- **128 rows**, **10 columns**, **25 exercises**
- Committed to GitHub while collecting

The program is a terminal menu.
It uses **pandas**, **matplotlib** and **SQLite**.

# Instructions for use

1. Install the libraries:
   ```
   pip install pandas matplotlib
   ```
2. Open the project folder.
3. Run the program:
   ```
   python scripts/gym_analisation.py
   ```
4. Type a number from the menu and press Enter.
5. Type `0` to exit.

To only run the cleaning:
```
python scripts/clean_data.py
```

# How it works:

**1. Cleaning (`clean_data.py`)**

When the program starts, it loads and cleans the raw CSV:
- Turns dates into real dates
- Removes extra spaces and makes text lowercase
- Changes PR from yes/no to 1/0
- Merges two names for the same exercise
- Drops missing values and duplicates
- Fixes the weekday so it matches the date
- Saves the data to an SQLite database
- Deletes impossible rows with SQL (negative weight, rest longer than duration, no sets)
- Loads it back sorted by date with SQL
- Saves `gym_training_cleaned.csv`

**2. Menu (`gym_analisation.py`)**

| Option | Section | What it does |
|---|---|---|
| 1 | Add data | Add one or more exercises (today or a chosen date) |
| 2 | View data | Show one day |
| 3 | View data | Show one exercise |
| 4 | View data | Show one muscle group |
| 5 | Graphs | Line chart of weight progress |
| 6 | Graphs | Pie chart of time per exercise in a muscle group |
| 7 | Graphs | Bar chart of minutes per muscle group |
| 8 | Statistics | Personal records per muscle group |
| 9 | Statistics | Training time vs rest for an exercise |
| 10 | Statistics | Average training volume for a muscle group |

Exercises and muscle groups are picked from a numbered list.
This stops typing mistakes.

![Menu](images/menu.png)

# Findings

**1. Am I getting stronger?**

No – not by weight.
- 23 of 25 exercises ended with a **lower** max weight than they started.
- 2 stayed the same. None went up.
- But reps went **up**. Average reps per exercise rose from about 39 to 46 in the last week.
- So I moved to lighter weight with more reps.
- All 14 personal records happened in the first 2 weeks.

![Weight progress](images/progress.png)

**2. Which muscle group do I train the most?**

**Legs** – 245 minutes, about 24% of all training time.

| Muscle group | Minutes | Share |
|---|---|---|
| legs | 245 | 23.5% |
| chest | 153 | 14.7% |
| biceps | 135 | 12.9% |
| ... | ... | ... |
| forearms | 36 | 3.5% |

Abs, thigh and forearms get the least (under 5% each).

![Most trained muscle group](images/most_trained.png)

**3. How much of my workout time is rest?**

About **62%** of the total time is rest.
- Average workout: about 58 minutes.
- Exercises also got shorter over time: 9.7 min on average in week 1, 7.1 min in the last week.

**What surprised me**
- My weights went down, not up.
- Rest takes more time than actual training.

**Limits of the data**
- Only 18 days – too short to see real strength changes.
- No weekend data.
- `max_weight_kg` is only the heaviest set.
- Machine and free weights can't be compared directly.

# List of files in the project

| Files | Source |
|-----------|-----------|
| `data/gym_training.csv` | Recorded by me |
| `data/gym_training_cleaned.csv` | Created by `clean_data.py` |
| `data/gym.db` | Created by `clean_data.py` |
| `scripts/clean_data.py` | Self written, SQL step with help from Claude |
| `scripts/gym_analisation.py` | Self written, menu design and `pick()` with help from Claude |
| `.gitignore` | Self written |

# References
* [pandas documentation](https://pandas.pydata.org/docs/)
* [matplotlib documentation](https://matplotlib.org/stable/)
* [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html)
* [Claude (AI assistant)](https://claude.ai) – help with the menu design, cleaning ideas, SQL step and bug fixing

# What I am most proud of in the assignment

- The data is completely my own.
- I recorded every workout for over 3 weeks.
- The menu is clear and colourful.
- You can add new workouts from the program.

# What I learned

- How to clean data with pandas.
- How to use `groupby` to compare groups.
- How to make line, pie and bar charts with matplotlib.
- How to save data to SQLite and use SQL queries.
- Collecting real data is harder than it looks.
