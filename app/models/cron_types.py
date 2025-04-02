from exceptions.cron_exceptions import InvalidValueException, InvalidCommaPattern, InvalidRangePattern,InvalidStepRangePattern, InvalidNumberPattern, InvalidWildcardPattern
from models.cron_patterns import WildcardTypePattern, CommaTypePattern, RangeTypePattern, RangeStepTypePattern, NumberPattern

import re

class BaseType:
    def __init__(self, field, field_type, min_value, max_value):
        self.field_type = field_type
        self.min_value = min_value
        self.max_value = max_value
        self.field = field


    def validate_digit(self, value : str):
        """
        Validates that the string value is a number
        """
        if not value.isdigit():
            raise InvalidValueException(f'Field {self.field_type} with value {self.field} is not a number')
        return True

    def validate_range(self, value: str):
        """
        Validates that the value is in the correct range
        """
        self.validate_digit(value)
        if not (self.min_value <= int(value) <= self.max_value):
            raise InvalidValueException(f"Field {self.field} of type {self.field_type} must be between {self.min_value} and {self.max_value}")
        return True



class WildcardType(BaseType):
    REGEX_PATTERN =WildcardTypePattern.REGEX_PATTERN   
    
    def __init__(self, field, min_value, max_value, field_type):

        if not re.match(WildcardType.REGEX_PATTERN, field):
            raise InvalidWildcardPattern(f"Field {field} doesn't have a valid Format. There should only be a single asterik *")

        super().__init__(field, field_type, min_value, max_value)

    def get_values(self):
        return list(range(self.min_value, self.max_value + 1))


class CommaType(BaseType):
    REGEX_PATTERN =CommaTypePattern.REGEX_PATTERN
    def __init__(self, field, min_value, max_value, field_type):
        
        if not re.match(CommaType.REGEX_PATTERN, field):
            raise InvalidCommaPattern(f"Field {field} doesn't have a valid Format. Numbers must be separated by , (commas).")
        super().__init__(field, field_type, min_value, max_value)


    def get_values(self):
        result = []
        for value in self.field.split(','):
            self.validate_range(value)
            result.append(int(value))
        return result


class RangeType(BaseType):
    REGEX_PATTERN =RangeTypePattern.REGEX_PATTERN

    def __init__(self, field, min_value, max_value, field_type):

        if not re.match(RangeType.REGEX_PATTERN, field):
            raise InvalidRangePattern(f"Field {field} doesn't have a valid Format. Numbers must be separated by - (hyphen).")
        
        super().__init__(field, field_type, min_value, max_value)

    def get_values(self):
        range_min, range_max = self.field.split('-')
        self.validate_range(range_min)
        self.validate_range(range_max)
        if int(range_min) > int(range_max):
            raise InvalidValueException(f"Invalid range. Field {self.field} of type {self.field_type} have range {range_min} > {range_max}")
        return list(range(int(range_min), int(range_max) + 1))


class RangeStepType(BaseType):
    REGEX_PATTERN =RangeStepTypePattern.REGEX_PATTERN
    
    def __init__(self, field, min_value, max_value, field_type):
        if not re.match(RangeStepType.REGEX_PATTERN, field):
            raise InvalidStepRangePattern(f"Field {field} doesn't have a valid Format. It can only be of types : a-b/n OR */n OR a/n")

        super().__init__(field, field_type, min_value, max_value)


    def get_range(self, range_step):
        """Returns the range of values in Range/Step expression
        Possible range values in Range/Step expression can be :
        1. Asterisk     : */n       where * is the range from minimum to maximum value
        1. Range        : a-b/n     where a-b is the range
        1. Single Value : x/n       where a is the range from minimum starting point x to maximum value

        INPUT : string
        OUTPUT : list of numerical values
        """
        if range_step.strip() == "":
            raise InvalidValueException(f'Field {self.field_type} with value {self.field} does not have a valid range.')
        if range_step == '*':
            return WildcardType(range_step, self.min_value, self.max_value, self.field_type).get_values()
        elif '-' in range_step :
            return RangeType(range_step, self.min_value, self.max_value, self.field_type).get_values()
        else:
            return RangeType(f"{range_step}-{self.max_value}", self.min_value, self.max_value, self.field_type).get_values()
            

    def get_values(self) :
        range_step, step = self.field.split('/')
        range_list = self.get_range(range_step)
        result = range_list[::int(step)]

        return result


class NumberType(BaseType):
    REGEX_PATTERN =NumberPattern.REGEX_PATTERN
    def __init__(self, field, min_value, max_value, field_type) :

        if not re.match(NumberType.REGEX_PATTERN, field):
            raise InvalidNumberPattern(f"Field {field} doesn't have a valid Format. It can only be a single number.")

        super().__init__(field, field_type, min_value, max_value)

    def get_values(self):
        self.validate_range(self.field)
        return [int(self.field)]
