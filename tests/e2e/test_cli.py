
import subprocess
import pytest

def run_cli(cron_expression):
    command = f'python app/main.py "{' '.join(cron_expression)}"'
    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )
    return result.stdout, result.stderr, result.returncode

@pytest.mark.parametrize( 
    "cron_expression, expected_output",
    [
        (["*/15", "0", "1,15", "*", "*", "/usr/bin/command"], 
         ["minute        0 15 30 45",
          "hour          0",
          "day of month  1 15",
          "month         1 2 3 4 5 6 7 8 9 10 11 12",
          "day of week   1 2 3 4 5",
          "command       /usr/bin/command"]),

        (["*", "*", "*", "*", "*", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(0, 60)))}",
         f"hour          {" ".join(str(x) for x in list(range(0, 24)))}",
         f"day of month  {" ".join(str(x) for x in list(range(1, 32)))}",
         f"month         {" ".join(str(x) for x in list(range(1, 13)))}",
         f"day of week   {" ".join(str(x) for x in list(range(1, 8)))}",
         f"command       /usr/bin/command"]),

        (["*/5", "*/2", "*/3", "*/4", "*/5", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(0, 60, 5)))}",
        f"hour          {" ".join(str(x) for x in list(range(0, 24, 2)))}",
        f"day of month  {" ".join(str(x) for x in list(range(1, 32, 3)))}",
        f"month         {" ".join(str(x) for x in list(range(1, 13, 4)))}",
        f"day of week   {" ".join(str(x) for x in list(range(1, 8, 5)))}",
        f"command       /usr/bin/command"]),

        (["1-5", "1-5", "1-5", "1-5", "1-5", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(1, 6)))}",
        f"hour          {" ".join(str(x) for x in list(range(1, 6)))}",
        f"day of month  {" ".join(str(x) for x in list(range(1, 6)))}",
        f"month         {" ".join(str(x) for x in list(range(1, 6)))}",
        f"day of week   {" ".join(str(x) for x in list(range(1, 6)))}",
        f"command       /usr/bin/command"]),
        
        (["1,2,3", "1,2,3", "1,2,3", "1,2,3", "1,2,3", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(1, 4)))}",
        f"hour          {" ".join(str(x) for x in list(range(1, 4)))}",
        f"day of month  {" ".join(str(x) for x in list(range(1, 4)))}",
        f"month         {" ".join(str(x) for x in list(range(1, 4)))}",
        f"day of week   {" ".join(str(x) for x in list(range(1, 4)))}",
        f"command       /usr/bin/command"]),

        (["1", "2", "3", "4", "5", "/usr/bin/command"],
        [f"minute        1",
        f"hour          2",
        f"day of month  3",
        f"month         4",
        f"day of week   5",
        f"command       /usr/bin/command"]),

        (["1-5/2", "1-5/2", "1-5/2", "1-5/2", "1-5/2", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(1, 6, 2)))}",
        f"hour          {" ".join(str(x) for x in list(range(1, 6, 2)))}",
        f"day of month  {" ".join(str(x) for x in list(range(1, 6, 2)))}",
        f"month         {" ".join(str(x) for x in list(range(1, 6, 2)))}",
        f"day of week   {" ".join(str(x) for x in list(range(1, 6, 2)))}",
        f"command       /usr/bin/command"]),

        (["1/10", "2/5", "3/2", "4/1", "5/1", "/usr/bin/command"],
        [f"minute        {" ".join(str(x) for x in list(range(1, 61, 10)))}",
        f"hour          {" ".join(str(x) for x in list(range(2, 25, 5)))}",
        f"day of month  {" ".join(str(x) for x in list(range(3, 33, 2)))}",
        f"month         {" ".join(str(x) for x in list(range(4, 13, 1)))}",
        f"day of week   {" ".join(str(x) for x in list(range(5, 8, 1)))}",
        f"command       /usr/bin/command"]),

            
    ]
)
def test_main_valid_values(cron_expression, expected_output):
    output, error, returncode = run_cli(cron_expression)
    assert returncode == 0
    for line in expected_output:
        assert line in output
    assert error == ""

@pytest.mark.parametrize(
    "cron_expression, expected_error",
    [
        (["*/15"], "must contain 6 arguments"),
        (["@abc", "0", "1,15", "*", "*", "/usr/bin/command"], "is not a valid field type"),
        (["10-5", "*", "*", "*", "*", "/usr/bin/command"], "Invalid range. Field 10-5 of type minute have range 10 > 5"),
        (["1-100", "*", "*", "*", "*", "/usr/bin/command"], "Field 1-100 of type minute must be between 0 and 59"),
    ])
def test_main_invalid_values(cron_expression, expected_error):
    output, error, returncode = run_cli(cron_expression)
    assert returncode != 0
    assert expected_error in output

