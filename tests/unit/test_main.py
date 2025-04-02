import pytest
from unittest.mock import patch
from app.main import main

CRON_EXP_LEN = 6

@pytest.fixture
def mock_cron_parser():
    with patch('app.main.CronParser') as mock:
        yield mock

def test_main_success(mock_cron_parser, capsys):
    mock_cron_parser.return_value.parse_cron.return_value = None
    mock_cron_parser.return_value.get_output.return_value = [
        "minute         0 15 30 45",
        "hour           0",
        "day of month   1 15",
        "month          1 2 3 4 5 6 7 8 9 10 11 12",
        "day of week    1 2 3 4 5",
        "command        /usr/bin/command"
    ]

    main(["*/15", "0", "1,15", "*", "*", "/usr/bin/command"])

    captured = capsys.readouterr()
    assert "minute         0 15 30 45" in captured.out
    assert "hour           0" in captured.out
    assert "day of month   1 15" in captured.out
    assert "month          1 2 3 4 5 6 7 8 9 10 11 12" in captured.out
    assert "day of week    1 2 3 4 5" in captured.out
    assert "command        /usr/bin/command" in captured.out


def test_main_invalid(mock_cron_parser, capsys):
    mock_cron_parser.side_effect = Exception("must contain 6 arguments")

    with pytest.raises(SystemExit) as excinfo:
        main(["*/15", "0", "1,15", "*", "*"])

    assert excinfo.value.code == 1
    captured = capsys.readouterr()
    assert "must contain 6 arguments" in captured.out



 