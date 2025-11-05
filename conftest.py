import pytest
from practicum.burger import Burger


@pytest.fixture
def burger():
    return Burger()
