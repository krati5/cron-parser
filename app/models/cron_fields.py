import re
from models.cron_types import WildcardType, CommaType, RangeType, RangeStepType, NumberType
from exceptions.cron_exceptions import InvalidFieldType
from models.cron_patterns import WildcardTypePattern, CommaTypePattern, RangeTypePattern, RangeStepTypePattern, NumberPattern

class Field:
    def __init__(self, field, min_value, max_value, field_type):
        self.field = field
        self.field_type = field_type
        self.min_value = min_value
        self.max_value = max_value

    def get_values(self) -> list[int] :
        """
        Return a list of integer values based on the Field type
        """
            
        if re.match(WildcardTypePattern.REGEX_PATTERN, self.field.strip()):
            obj = WildcardType(self.field, self.min_value, self.max_value, self.field_type)
            return obj.get_values()

        elif re.match(RangeStepTypePattern.REGEX_PATTERN, self.field.strip()):
            obj = RangeStepType(self.field, self.min_value, self.max_value, self.field_type)
            return obj.get_values()

        elif re.match(RangeTypePattern.REGEX_PATTERN, self.field.strip()):
            obj = RangeType(self.field, self.min_value, self.max_value, self.field_type)
            return obj.get_values()

        elif re.match(CommaTypePattern.REGEX_PATTERN, self.field.strip()):
            obj = CommaType(self.field, self.min_value, self.max_value, self.field_type)
            return obj.get_values()

        elif re.match(NumberPattern.REGEX_PATTERN, self.field.strip()):
            obj = NumberType(self.field, self.min_value, self.max_value, self.field_type)
            return obj.get_values()
            
        else:
            raise InvalidFieldType(f"Value {self.field} is not a valid field type.")
        
     
        
class MinuteField(Field):
    FIELD_TYPE = "minute"
    MIN_VALUE = 0
    MAX_VALUE = 59
    
    def __init__(self, field):
        super().__init__(field, MinuteField.MIN_VALUE, MinuteField.MAX_VALUE, MinuteField.FIELD_TYPE)

    def get_values(self) -> list[int] :
        return super().get_values()


class HourField(Field):
    FIELD_TYPE = "hour"
    MIN_VALUE = 0
    MAX_VALUE = 23

    def __init__(self, field):
        super().__init__(field, HourField.MIN_VALUE, HourField.MAX_VALUE, HourField.FIELD_TYPE)

    def get_values(self) -> list[int] :
        return super().get_values()


class DayField(Field):
    FIELD_TYPE = "day of month"
    MIN_VALUE = 1
    MAX_VALUE = 31

    def __init__(self, field):
        super().__init__(field, DayField.MIN_VALUE, DayField.MAX_VALUE, DayField.FIELD_TYPE)

    def get_values(self) -> list[int] :
        return super().get_values()


class MonthField(Field):
    FIELD_TYPE = "month"
    MIN_VALUE = 1
    MAX_VALUE = 12

    def __init__(self, field):
        super().__init__(field, MonthField.MIN_VALUE, MonthField.MAX_VALUE, MonthField.FIELD_TYPE)

    def get_values(self) -> list[int] :
        return super().get_values()


class WeekDayField(Field):
    FIELD_TYPE = "day of week"
    MIN_VALUE = 1
    MAX_VALUE = 7

    def __init__(self, field):
        super().__init__(field, WeekDayField.MIN_VALUE, WeekDayField.MAX_VALUE, WeekDayField.FIELD_TYPE)

    def get_values(self) -> list[int] :
        return super().get_values()


class CommandField:
    FIELD_TYPE = "command"

    def __init__(self, field):
        self.field = field
        self.field_type = CommandField.FIELD_TYPE

    def get_values(self) -> list[str] :
        return [self.field]