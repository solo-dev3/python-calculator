from setuptools import setup, find_packages

setup(
    name='python-calculator',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'click>=8.0',
        'rich>=12.0',
    ],
    entry_points={
        'console_scripts': [
            'python-calculator=python_calculator.main:cli',
        ],
    },
)