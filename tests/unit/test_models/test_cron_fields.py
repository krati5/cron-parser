from app.models.cron_fields import Field, MinuteField, HourField, DayField, MonthField, WeekDayField, CommandField
from exceptions.cron_exceptions import InvalidFieldType

from unittest.mock import patch
import pytest
import sys

class TestField:
    def test_initialization(self):
        field = Field("*/5", 0, 59, "minute")
        assert field.field == "*/5"
        assert field.min_value == 0
        assert field.max_value == 59
        assert field.field_type == "minute"

    @pytest.mark.parametrize('field, field_type, min_value, max_value, classname, expected',[
        ('*', 'minute', 0, 59, 'WildcardType', list(range(0,60))),
        ('1-10/5', 'minute', 0, 59, 'RangeStepType', [1,7]),
        ('5-15', 'minute', 0, 59, 'RangeType', list(range(5,16))),
        ('1,4,7', 'minute', 0, 59, 'CommaType', [1,4,7]),
        ('10', 'minute', 0, 59, 'NumberType', [10]),
    ])
        
    def test_get_values_valid(self, mock_field, field, field_type, min_value, max_value, classname, expected):
        mock_field.field = field
        mock_field.field_type = field_type
        mock_field.min_value = min_value
        mock_field.max_value = max_value
        with patch(f'app.models.cron_fields.{classname}') as mock_class:
            mock_class.return_value.get_values.return_value = expected
            assert mock_field.get_values() == expected
        mock_class.return_value.get_values.assert_called_once() 


    @pytest.mark.parametrize('field, field_type, min_value, max_value, exception, error',[
        ('@', 'minute', 0, 59, InvalidFieldType, "is not a valid field type."),
        ('a-10/5', 'minute', 0, 59, InvalidFieldType, "is not a valid field type."),
        ('5/*', 'minute', 0, 59, InvalidFieldType, "is not a valid field type."),
        ('1,4-9,7', 'minute', 0, 59, InvalidFieldType, "is not a valid field type.")
    ])
        
    def test_get_values_invalid(self, mock_field, field, field_type, min_value, max_value, exception, error):
        mock_field.field = field
        with pytest.raises(exception) as excinfo:
            mock_field.get_values()
        assert error in str(excinfo.value)


class TestMinuteField:
    def test_initialization(self):
        field = MinuteField("*/5")
        assert field.field == "*/5"
        assert field.min_value == 0
        assert field.max_value == 59
        assert field.field_type == "minute"


class TestHourField:
    def test_initialization(self):
        field = HourField("*/5")
        assert field.field == "*/5"
        assert field.min_value == 0
        assert field.max_value == 23
        assert field.field_type == "hour"

class TestDayField:
    def test_initialization(self):
        field = DayField("*/5")
        assert field.field == "*/5"
        assert field.min_value == 1
        assert field.max_value == 31
        assert field.field_type == "day of month"

class TestMonthField:
    def test_initialization(self):
        field = MonthField("*/5")
        assert field.field == "*/5"
        assert field.min_value == 1
        assert field.max_value == 12
        assert field.field_type == "month"


class TestWeekDayField:
    def test_initialization(self):
        field = WeekDayField("*/5")
        assert field.field == "*/5"
        assert field.min_value == 1
        assert field.max_value == 7
        assert field.field_type == "day of week"

class TestCommandField:
    def test_initialization(self):
        field = CommandField("*/5")
        assert field.field == "*/5"
        assert field.field_type == "command"

    def get_values(self, mock_command_field):
        mock_command_field.field = "/usr/bin/find"
        assert mock_command_field.get_values() == ["/usr/bin/find"]
