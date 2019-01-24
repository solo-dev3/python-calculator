import pytest
from python_calculator.utils import validate_input, format_output


def test_validate_input_valid():
    assert validate_input('hello', str) is True


def test_validate_input_invalid():
    with pytest.raises(TypeError):
        validate_input(123, str)


def test_format_output_text():
    data = {'key': 'value'}
    result = format_output(data, 'text')
    assert 'key: value' in result