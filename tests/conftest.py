import pytest
import logging as CommentLogger
from datetime import datetime

from py_logging import Logger
from py_logging.time_provision.providers.os_time_provider import OsTimeProvider

def construct_default_logger(stream) -> Logger:
    """Constructs the default logger for testing."""

    return Logger(fp = stream,
                  time_provider = OsTimeProvider(),
                  tz = datetime.now().astimezone().tzinfo)

@pytest.fixture(autouse=True)
def before_after_test():
    """Called before and after each test.
    The code before 'yield' is called before the 
    test and the code after it is called after the test."""

    # setup
    CommentLogger.info("### SETUP ###")

    yield

    # teardown
    CommentLogger.info("### TEARDOWN ###")
