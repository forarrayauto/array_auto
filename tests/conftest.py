import pytest
from _pytest.nodes import Item
from _pytest.runner import CallInfo
from _pytest.main import Session
from typing import Generator, Any


def pytest_sessionstart(session: Session) -> None:
    pass

def pytest_sessionfinish(session: Session, exitstatus: int) -> None:
    pass