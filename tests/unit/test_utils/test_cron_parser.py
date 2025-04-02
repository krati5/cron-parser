from app.utils.cron_parser import CronParser
from exceptions.cron_exceptions import InvalidArgumentCount
from unittest.mock import patch
import argparse
from exceptions.cron_exceptions import InvalidFieldType

import pytest


class TestCronParser:
    def test_initialization_valid(self):
        cron_expression = "*/5 1,2,3 5 1-5 * user/bin"
        size = 6
        cron_parser = CronParser(cron_expression, size)
        assert cron_parser.cron_list == ['*/5','1,2,3','5','1-5','*','user/bin']
        assert cron_parser.size == size

    def test_initialization_invalid(self):
        cron_expression = "*/5 1,2,3 5"
        size = 6
        with pytest.raises(InvalidArgumentCount) as excinfo:
            cron_parser = CronParser(cron_expression, size)
        assert f"must contain {size} arguments" in str(excinfo.value) 

   
    def test_parse_cron_valid(self, mock_cronparser, mock_minute_field, mock_hour_field, mock_day_field, mock_month_field, mock_weekday_field, mock_command_field):
        MINUTE_RESULT = list(range(0, 60, 5))
        HOUR_RESULT = [1, 2, 3]
        DAY_RESULT = [5]
        MONTH_RESULT = [1, 2, 3, 4, 5]
        WEEKDAY_RESULT = [1, 2, 3, 4, 5, 6, 7]
        COMMAND_RESULT = ['user/bin']

        mock_cronparser.cron_list = ['*/5','1,2,3','5','1-5','*','user/bin']
        mock_minute_field.FIELD_TYPE = "minute"
        mock_hour_field.FIELD_TYPE = "hour"
        mock_day_field.FIELD_TYPE = "day"
        mock_month_field.FIELD_TYPE = "month"
        mock_weekday_field.FIELD_TYPE = "day of week"
        mock_command_field.FIELD_TYPE = "command"

        mock_minute_field.return_value.get_values.return_value = MINUTE_RESULT
        mock_hour_field.return_value.get_values.return_value = HOUR_RESULT
        mock_day_field.return_value.get_values.return_value = DAY_RESULT
        mock_month_field.return_value.get_values.return_value = MONTH_RESULT
        mock_weekday_field.return_value.get_values.return_value = WEEKDAY_RESULT
        mock_command_field.return_value.get_values.return_value = COMMAND_RESULT

        result = mock_cronparser.parse_cron()

        assert result == {
            'minute': MINUTE_RESULT,
            'hour': HOUR_RESULT,
            'day': DAY_RESULT,
            'month': MONTH_RESULT,
            'day of week': WEEKDAY_RESULT,
            'command': COMMAND_RESULT
        }

    def test_get_output(self, mock_cronparser):
        mock_cronparser.field_values = {
            'minute': [0, 5, 10],
            'hour': [1, 2, 3],
            'day': [5],
            'month': [1, 2, 3],
            'day of week': [1, 2, 3],
            'command': ['user/bin']
        }

        expected_output = [
            "minute        0 5 10",
            "hour          1 2 3",
            "day           5",
            "month         1 2 3",
            "day of week   1 2 3",
            "command       user/bin"
        ]

        assert mock_cronparser.get_output() == expected_output

    