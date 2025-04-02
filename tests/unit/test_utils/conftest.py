
import pytest
from unittest.mock import patch

from models.cron_fields import MinuteField, HourField, DayField, MonthField, WeekDayField, CommandField
from app.utils.cron_parser import CronParser

@pytest.fixture
def mock_cronparser():
    with patch.object(CronParser, '__init__', return_value=None):
        obj = CronParser()
        yield obj

@pytest.fixture
def mock_minute_field():
    with patch('app.utils.cron_parser.MinuteField') as mock_minute_field:
        yield mock_minute_field

@pytest.fixture
def mock_hour_field():
    with patch('app.utils.cron_parser.HourField') as mock_hour_field:
        yield mock_hour_field

@pytest.fixture
def mock_day_field():
    with patch('app.utils.cron_parser.DayField') as mock_day_field:
        yield mock_day_field

@pytest.fixture
def mock_month_field():
    with patch('app.utils.cron_parser.MonthField') as mock_month_field:
        yield mock_month_field

@pytest.fixture
def mock_weekday_field():
    with patch('app.utils.cron_parser.WeekDayField') as mock_weekday_field:
        yield mock_weekday_field

@pytest.fixture
def mock_command_field():
    with patch('app.utils.cron_parser.CommandField') as mock_command_field:
        yield mock_command_field
