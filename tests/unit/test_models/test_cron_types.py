
import pytest
from app.models.cron_types import BaseType, WildcardType, CommaType, RangeType, RangeStepType, NumberType
from app.exceptions.cron_exceptions import InvalidValueException
from unittest.mock import patch

class TestBaseType:

    def test_initialization(self):
        base_type = BaseType('4-6', 'minute', 0, 59)
        assert base_type.field_type == 'minute'
        assert base_type.min_value ==  0
        assert base_type.max_value ==  59
        assert base_type.field == '4-6'

    @pytest.mark.parametrize('value, expected',[
        ('42', True),
        ('0', True),
        ('59', True),
        ('10', True),
    ])
    def test_validate_digit_valid(self, mock_basetype, value, expected):
        assert mock_basetype.validate_digit(value) == expected


    @pytest.mark.parametrize('value, error',[
        ('', "not a number"),
        ('abc', "not a number"),
        ('12a', "not a number"),
        ('2@3', "not a number")
    ])
    def test_validate_digit_invalid(self, mock_basetype, value, error):
        mock_basetype.field = value
        mock_basetype.field_type = "test"
        with pytest.raises(Exception) as excinfo:
            mock_basetype.validate_digit(value)
        assert error in str(excinfo.value)


    @pytest.mark.parametrize('value, min_value, max_value, expected',[
        ('30', 1, 31, True),
        ('0', 0,23, True),
        ('59', 0,59, True),
        ('5', 1,7, True),
    ])
    def test_validate_range_valid(self, mock_basetype, mock_validate_digit, value, min_value, max_value, expected):
        mock_validate_digit.return_value = True
        mock_basetype.min_value = min_value
        mock_basetype.max_value = max_value
        assert mock_basetype.validate_range(value) == expected


    @pytest.mark.parametrize('value, min_value, max_value, error',[
        ('59', 1, 31, "must be between 1 and 31"),
        ('42', 0,23, "must be between 0 and 23"),
    ])
    def test_validate_range_invalid(self, mock_basetype, mock_validate_digit, value, min_value, max_value, error):
        mock_validate_digit.return_value = True
        mock_basetype.min_value = min_value
        mock_basetype.max_value = max_value
        mock_basetype.field = value
        mock_basetype.field_type = "test"
        with pytest.raises(Exception) as excinfo:
            mock_basetype.validate_range(value)
        assert error in str(excinfo.value)


class TestWildcardType:
    def test_initialization_valid(self):
        wildcard_type = WildcardType('*', 0, 59, 'minute')
        assert wildcard_type.field == '*'
        assert wildcard_type.min_value == 0
        assert wildcard_type.max_value == 59
        assert wildcard_type.field_type == 'minute'

    @pytest.mark.parametrize('field, error',[
        ('*1', "doesn't have a valid Format"),
        ('13',"doesn't have a valid Format")
    ])
    def test_initialization_invalid(self, field, error):
        with pytest.raises(Exception) as excinfo:
            wildcard_type = WildcardType(field, 0, 59, 'minute')
        assert error in str(excinfo.value)


    @pytest.mark.parametrize("min_value, max_value, expected", [
        (1, 7, list(range(1, 8))),
        (1, 31, list(range(1, 32))),
    ])
    def test_get_values(self, mock_wildcardtype, min_value, max_value, expected):
        mock_wildcardtype.min_value = min_value
        mock_wildcardtype.max_value = max_value
        assert mock_wildcardtype.get_values() == expected

 
class TestCommaType:
    def test_initialization_valid(self):
        comma_type = CommaType('1,2,3', 0, 59, 'minute')
        assert comma_type.field == '1,2,3'
        assert comma_type.min_value == 0
        assert comma_type.max_value == 59
        assert comma_type.field_type == 'minute'

    @pytest.mark.parametrize('field, error',[
        ('1,3,hello', "doesn't have a valid Format"),
        ('1,,4',"doesn't have a valid Format"),
        ('1-5',"doesn't have a valid Format"),
        ('',"doesn't have a valid Format"),
        (',,,',"doesn't have a valid Format"),
        (',1,',"doesn't have a valid Format"),
    ])
    def test_initialization_invalid(self, field, error):
        with pytest.raises(Exception) as excinfo:
            comma_type = CommaType(field, 0, 59, 'minute')
        assert error in str(excinfo.value)


    @pytest.mark.parametrize("field, min_value, max_value, expected", [
        ('1,2,3', 1, 7, [1,2,3]),
        ('6,10,15', 1, 31, [6,10,15])
        
    ])
    def test_get_values_valid(self, mock_commatype, mock_validate_range, field, min_value, max_value, expected):
        mock_validate_range.return_value = True
        mock_commatype.field = field
        
        assert mock_commatype.get_values() == expected


    @pytest.mark.parametrize('field, min_value, max_value, error',[
        ('1,50', 1, 31, "must be between 1 and 31"),
    ])
    def test_get_values_exception(self, mock_commatype, mock_validate_range, field, min_value, max_value, error):
        mock_validate_range.side_effect = InvalidValueException(f"Field {field} of type test must be between {min_value} and {max_value}")
        mock_commatype.field = field
        
        with pytest.raises(Exception) as excinfo:
            mock_commatype.get_values()
        assert error in str(excinfo.value)


class TestRangeType:
    def test_initialization_valid(self):
        range_type = RangeType('4-7', 0, 59, 'minute')
        assert range_type.field == '4-7'
        assert range_type.min_value == 0
        assert range_type.max_value == 59
        assert range_type.field_type == 'minute'

    @pytest.mark.parametrize('field, error',[
        ('4-7-6', "doesn't have a valid Format"),
        ('1-hello',"doesn't have a valid Format"),
        ('42',"doesn't have a valid Format")
    ])
    def test_initialization_invalid(self, field, error):
        with pytest.raises(Exception) as excinfo:
            range_type = RangeType(field, 0, 59, 'minute')
        assert error in str(excinfo.value)


    @pytest.mark.parametrize("field, min_value, max_value, expected", [
        ('1-3', 1, 7, [1,2,3]),
        ('6-15', 1, 31, list(range(6,16))),
    ])
    def test_get_values_valid(self, mock_rangetype, mock_validate_range, field, min_value, max_value, expected):
        mock_validate_range.return_value = True
        mock_rangetype.field = field
        assert mock_rangetype.get_values() == expected

    @pytest.mark.parametrize('field, min_value, max_value, error',[
        ('10-5', 1, 31, "Invalid range")
    ])
    def test_get_values_minrange_greater_than_maxrange(self, mock_rangetype, mock_validate_range, field, min_value, max_value, error):
        mock_rangetype.field = field
        mock_rangetype.field_type = "test"
        
        with pytest.raises(Exception) as excinfo:
            mock_rangetype.get_values()
        assert error in str(excinfo.value)

    @pytest.mark.parametrize('field, min_value, max_value, error',[
        ('1-91', 1, 31, "must be between 1 and 31")
    ])
    def test_get_values_exception(self, mock_rangetype, mock_validate_range, field, min_value, max_value, error):
        mock_validate_range.side_effect = InvalidValueException(f"Field {field} of type test must be between {min_value} and {max_value}")
        mock_rangetype.field = field
        
        with pytest.raises(Exception) as excinfo:
            mock_rangetype.get_values()
        assert error in str(excinfo.value)


class TestRangeStepType:
    def test_initialization_valid(self):
        range_step_type = RangeStepType('*/15', 0, 59, 'minute')
        assert range_step_type.field == '*/15'
        assert range_step_type.min_value == 0
        assert range_step_type.max_value == 59
        assert range_step_type.field_type == 'minute'

    @pytest.mark.parametrize('field, error',[
        ('4/7/9', "doesn't have a valid Format"),
        ('-/9',"doesn't have a valid Format"),
        ('42',"doesn't have a valid Format"),
        ('12/y',"doesn't have a valid Format"),
        ('1,2,4/15', "doesn't have a valid Format"),
        ('10/2-4', "doesn't have a valid Format"),
        ('10/*',"doesn't have a valid Format")
    ])
    def test_initialization_invalid(self, field, error):
        with pytest.raises(Exception) as excinfo:
            range_step_type = RangeStepType(field, 0, 59, 'minute')
        assert error in str(excinfo.value)


    @pytest.mark.parametrize("field, min_value, max_value, expected, expected_range", [
        ('*/15', 0, 59, [0, 15, 30, 45], list(range(0, 60))),
        ('20-50/15', 0, 59, [20, 35, 50], list(range(20, 51))),
        ('30/15', 0, 59, [30, 45], list(range(30, 60))),
    ])
    def test_get_values_valid(self, mock_rangesteptype, mock_rangestep_get_range, field, min_value, max_value, expected, expected_range):
        mock_rangesteptype.field = field
        mock_rangestep_get_range.return_value = expected_range
        
        assert mock_rangesteptype.get_values() == expected


    @pytest.mark.parametrize('field, min_value, max_value, error',[
        ('9/5', 1, 7, "must be between 1 and 7"),
        ('2-10/5', 1, 7, "must be between 1 and 7"),
        ('8/10', 1, 7, "must be between 1 and 7")
    ])
    def test_get_values_invalid(self, mock_rangesteptype, mock_rangestep_get_range, field, min_value, max_value, error):
        mock_rangesteptype.field = field
        mock_rangestep_get_range.side_effect = InvalidValueException(f"Field {field} of type test must be between {min_value} and {max_value}")

        with pytest.raises(Exception) as excinfo:
            mock_rangesteptype.get_values()
        assert error in str(excinfo.value)

class TestNumberType:
    def test_initialization_valid(self):
        number_type = NumberType('15', 0, 59, 'minute')
        assert number_type.field == '15'
        assert number_type.min_value == 0
        assert number_type.max_value == 59
        assert number_type.field_type == 'minute'

    @pytest.mark.parametrize('field, error',[
        ('a', "doesn't have a valid Format"),
        ('9a',"doesn't have a valid Format"),
        ('12/y',"doesn't have a valid Format"),
        ('1,2,4/15', "doesn't have a valid Format"),
        ('10/2-4', "doesn't have a valid Format"),
        ('10/*',"doesn't have a valid Format")
    ])
    def test_initialization_invalid(self, field, error):
        with pytest.raises(Exception) as excinfo:
            number_type = NumberType(field, 0, 59, 'minute')
        assert error in str(excinfo.value)


    @pytest.mark.parametrize("field, min_value, max_value, expected", [
        ('15', 0, 59, [15]), # single value
        ('0', 0, 59, [0]), # single value
        ('59', 0, 59, [59]), # single value
    ])
    def test_get_values_valid(self, mock_numbertype, mock_validate_range, field, min_value, max_value, expected):
        mock_numbertype.field = field
        mock_validate_range.return_value = True
        
        assert mock_numbertype.get_values() == expected


    @pytest.mark.parametrize('field, min_value, max_value, error',[
        ('60', 0, 59, "must be between 0 and 59")
    ])
    def test_get_values_invalid(self, mock_numbertype, mock_validate_range, field, min_value, max_value, error):
        mock_numbertype.field = field
        mock_validate_range.side_effect = InvalidValueException(f"Field {field} of type test must be between {min_value} and {max_value}")

        with pytest.raises(Exception) as excinfo:
            mock_numbertype.get_values()
        assert error in str(excinfo.value)	
