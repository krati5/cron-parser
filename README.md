## Cron Expression Parser

Cron Expression Parser is a command line application or script that parses a cron  string and expands each field
to show the times at which it will run.

The input cron expression consists of five time fields (minute, hour, day of month, month, and day of week) and a command

The cron string is be passed to the application as a single argument.

The output is formatted as a table with the field name taking the first 14 columns and the times as a space-separated list following it.

Example:

Input: 
python main.py "*/15 0 1,15 * 1-5 /usr/bin/find"

Output:
minute 0 15 30 45
hour 0
day of month 1 15
month 1 2 3 4 5 6 7 8 9 10 11 12
day of week 1 2 3 4 5
command /usr/bin/find

## Steps to Run the code

# Create Virtual Environment
python -m venv venv

# Activate Virtual Environment
venv\Scripts\activate

# Install dependencies
pip install -r .\requirements.txt

# Run CLI
cd app
python main.py */15 0 1,15 * 1-5 /usr/bin/find

## Steps to test the code
# Run Tests
pytest
