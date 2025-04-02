

class WildcardTypePattern:
    REGEX_PATTERN = r"^\*$" 

class CommaTypePattern:
    REGEX_PATTERN = r"^(\d+)(,\d+)+$"

class RangeTypePattern:
    REGEX_PATTERN = r"^(\d+)-(\d+)$"

class RangeStepTypePattern:
    REGEX_PATTERN = r"^(\d+-\d+|\*|\d+)\/\d+$"

class NumberPattern:
    REGEX_PATTERN = r"^\d+$"

