import re
from models.cron_fields import MinuteField, HourField, DayField, MonthField, WeekDayField, CommandField
from exceptions.cron_exceptions import InvalidArgumentCount

class CronParser:

    def __init__(self, cron_expression, size):
        if len(cron_expression.split()) != size:
            raise InvalidArgumentCount(f"Argument {cron_expression.split()} must contain {size} arguments.")

        self.cron_list = cron_expression.split()
        self.size = size


    def parse_cron(self):
        self.field_values = {
            f"{MinuteField.FIELD_TYPE}": MinuteField(self.cron_list[0]).get_values(),
            f"{HourField.FIELD_TYPE}": HourField(self.cron_list[1]).get_values(),
            f"{DayField.FIELD_TYPE}": DayField(self.cron_list[2]).get_values(),
            f"{MonthField.FIELD_TYPE}": MonthField(self.cron_list[3]).get_values(),
            f"{WeekDayField.FIELD_TYPE}": WeekDayField(self.cron_list[4]).get_values(),
            f"{CommandField.FIELD_TYPE}": CommandField(self.cron_list[5]).get_values(),
        }
        return self.field_values

    def get_output(self):
        output = []
        for field_name, values in self.field_values.items():
            output.append(f"{field_name:<14}{" ".join(str(value) for value in values)}")

        return output
