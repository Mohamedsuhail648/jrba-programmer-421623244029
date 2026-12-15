# jrba-programmer-421623244029
JRBA Section 2 - Software Programmer Practical Assessment
# Vaigai Parcel Service

A Python command-line application for parcel booking,
billing, parcel validation and shortest route calculation.

## Requirements

- Python 3
- pytest

## Commands

| Command | What it does | Exit code |
|---|---|---|
| python vps.py summary data/bookings.csv | Shows booking summary | 0 success, 1 error |
| python vps.py export data/bookings.csv out/report.json | Exports JSON report | 0 success, 1 error |
| python vps.py route Tiruchirappalli Madurai | Finds shortest route | 0 success, 1 error |

## Run tests

python -m pytest -v
