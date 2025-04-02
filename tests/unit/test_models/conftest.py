from app.models.cron_types import BaseType, WildcardType, CommaType, RangeType, RangeStepType, NumberType
from app.models.cron_fields import Field, CommandField
from unittest.mock import patch
import pytest

@pytest.fixture
def mock_validate_range():
    with patch('app.models.cron_types.BaseType.validate_range') as mock:
        yield mock

@pytest.fixture
def mock_validate_digit():
    with patch('app.models.cron_types.BaseType.validate_digit') as mock:
        yield mock

@pytest.fixture
def mock_rangestep_get_range():
    with patch('app.models.cron_types.RangeStepType.get_range') as mock:
        yield mock

@pytest.fixture
def mock_basetype():
    with patch.object(BaseType, '__init__', return_value=None):
        obj = BaseType()
        yield obj

@pytest.fixture
def mock_wildcardtype():
    with patch.object(WildcardType, '__init__', return_value=None):
        obj = WildcardType()
        yield obj


@pytest.fixture
def mock_rangetype():
    with patch.object(RangeType, '__init__', return_value=None):
        obj = RangeType()
        yield obj


@pytest.fixture
def mock_commatype():
    with patch.object(CommaType, '__init__', return_value=None):
        obj = CommaType()
        yield obj

@pytest.fixture
def mock_rangesteptype():
    with patch.object(RangeStepType, '__init__', return_value=None):
        obj = RangeStepType()
        yield obj

@pytest.fixture
def mock_numbertype():
    with patch.object(NumberType, '__init__', return_value=None):
        obj = NumberType()
        yield obj

####### CRON FIELDS FIXTURES##########

@pytest.fixture
def mock_field():
    with patch.object(Field,'__init__', return_value=None):
        obj = Field()
        yield obj

@pytest.fixture
def mock_command_field():
    with patch.object(CommandField,'__init__', return_value=None):
        obj = CommandField()
        yield obj
