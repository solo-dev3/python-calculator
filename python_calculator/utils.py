import os
import json
from pathlib import Path


def load_config(config_path='config.json'):
    path = Path(config_path)
    if path.exists():
        with open(path, 'r') as f:
            return json.load(f)
    return {}


def save_data(data, output_path='output.json'):
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)


def format_output(data, fmt='text'):
    if fmt == 'json':
        return json.dumps(data, indent=2)
    return '\n'.join(f'{k}: {v}' for k, v in data.items())


def validate_input(value, expected_type=str):
    if not isinstance(value, expected_type):
        raise TypeError(f'Expected {expected_type.__name__}, got {type(value).__name__}')
    return True