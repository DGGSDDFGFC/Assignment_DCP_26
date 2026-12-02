# Assignment_DCP_26

### Proposal for assignmet
I will track my gym progress for at least 20 days 
(for now targeting for 30)

## Project description

For this project I recorded my own gym training. After each workout I wrote down every exercise I did: the date, which muscle group it trained, how long it took, sets, reps, the heaviest weight I used, whether it was a personal record, and how long I rested.

The data covers **18 training days** from **21 October to 13 November 2026** (weekdays only), with **128 rows** and **10 columns**. The data was committed to GitHub as I collected it.

The program is a menu in the terminal written in Python with **pandas** and **matplotlib**. It cleans the data when it starts, then lets the user:
- add new workouts
- view a selected day, exercise or muscle group
- see charts of weight progress and training time
- see statistics like personal record rate, rest time and training volume

## Files

| File | Description |
|---|---|
| `data/gym_training.csv` | Raw data, recorded by me by hand |
| `data/gym_training_cleaned.csv` | Cleaned data, created by `clean_data.py` |
| `data/gym.db` | SQLite database, created by `clean_data.py` |
| `scripts/clean_data.py` | Loads and cleans the raw data |
| `scripts/gym_analisation.py` | Main program with the menu, charts and statistics |
| `.gitignore` | Stops Python cache files from being uploaded |

To run the program, open the project folder and run:

```
python scripts/gym_analisation.py
```

## Questions

1. Am I getting stronger? Does my maximum weight go up over time for each exercise?
2. Which muscle group do I train the most, and which ones do I neglect?
3. How is my training time split between exercises in one muscle group?
4. Which muscle groups get the most personal records?
5. How much of my workout time is rest compared to actual training?
6. Which muscle groups get the most training volume (reps × weight)?
