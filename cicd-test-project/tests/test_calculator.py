import os
from src.calculator import add, discount

def test_add():
    assert add(2, 3) == 5

def test_discount():
    assert discount(100, 20) == 80

def test_scenario():
    assert os.getenv('SCENARIO') != 'test_failure', 'Intentional test failure for CI testing'
