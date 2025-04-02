## Cron Expression Parser

Cron Expression Parser is a command line application or script that parses a cron  string and expands each field
to show the times at which it will run.

The input cron expression consists of five time fields (minute, hour, day of month, month, and day of week) and a command

The cron string is be passed to the application as a single argument.

The output is formatted as a table with the field name taking the first 14 columns and the times as a space-separated list following it.

Example:

Input: 
`python main.py "*/15 0 1,15 * 1-5 /usr/bin/find"`

Output:
```
minute        0 15 30 45
hour          0
day of month  1 15
month         1 2 3 4 5 6 7 8 9 10 11 12
day of week   1 2 3 4 5
command       /usr/bin/find
```

## Range of Time Fields
| Field        | Min-Max Range |
| ------       | ------        |
| MINUTE       | 0-59 
|HOUR          | 0-23
|day of month  | 1-31
|day of week   | 1-7
|MINUTE        | 0-59

## Types of Values
| Field        | Min-Max Range   | Description|
| ------       | ------          | ------ |
|*             |Asterik          | numbers ranging from min to max value 
|10            |Numeric          | Single Number
|4-10          |Range            | numbers ranging from num1 to num2 
|1,3,4         |Comma Separated  | integer values
|*/5           |Step Range       | numbers ranging from min to max value in steps of step
|10-40/5       |Step Range       | numbers ranging from num1 to num2 value in steps of step
|10/5          |Step Range       | numbers ranging from num1 to max value in steps of step


## Steps to Run the code

# Install Python
`Install python 3.12+ from Python's official website`

# Install virutalenv
`pip install virtualenv`

# Create Virtual Environment
`python -m venv venv`

# Activate Virtual Environment
`venv\Scripts\activate`

# Install dependencies
`pip install -r .\requirements.txt`

# Run CLI
```
cd src/app
python main.py */15 0 1,15 * 1-5 /usr/bin/find
```

## Steps to test the code
# Run Tests
Run the below command from src folder
`pytest`
