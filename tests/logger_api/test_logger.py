import re, pytest
import logging as CommentLogger # used for printing test data
from datetime import datetime

from py_logging import Logger
from py_logging import LogLevel
from py_logging.time_provision.providers.os_time_provider import OsTimeProvider

from ..persistent_stream import PersistentMemoryBuf

#region config
LOG_MSG_RE_FORMAT = r"\[....-..-.. ..:..:..\.[0-9]+\]\[[0-9]+\.[0-9]+\] > \[{level}\] {message}\n"
OUT_STREAM:PersistentMemoryBuf
LOGGER:Logger
#endregion

def construct_default_logger() -> Logger:
    """Constructs the default logger for testing."""

    return Logger(fp = OUT_STREAM,
                  time_provider = OsTimeProvider(),
                  tz = datetime.now().astimezone().tzinfo)

#region setup/teardown
@pytest.fixture(autouse=True)
def before_after_test():
    """Called before and after each test.
    The code before 'yield' is called before the 
    test and the code after it is called after the test."""
    
    global LOGGER
    global OUT_STREAM

    # setup
    CommentLogger.info("### SETUP ###")
    OUT_STREAM = PersistentMemoryBuf() # in-memory text stream; renewed before each test because the Logger object closes the stream when destructed

    LOGGER = construct_default_logger() # new Logger object created for each test to be able to test constructor and destructor behaviour

    yield

    # teardown
    CommentLogger.info("### TEARDOWN ###")

    # clear text stream
    OUT_STREAM.seek(0)
    OUT_STREAM.truncate(0)

#endregion

#region tests
def test_log_header():
    """Checks if the log header is written."""
    global LOGGER
    global OUT_STREAM

    # output
    output = OUT_STREAM.getvalue() # already written when the object was instantiated (test setup)
    CommentLogger.info(f"Output: {output}")

    # format expected output
    expected_output = Logger._LOG_HEADER.format(tz = "[a-zA-Z0-9]+",
                                                time_provider = "[a-zA-Z0-9]+",
                                                ts = r"[:0-9\-\. ]+").replace(".","\\.")
    CommentLogger.info(f"Expected output pattern: {expected_output}")

    # check output
    assert re.fullmatch(expected_output,
                        output), "Unexpected log file header! Check the log."

def test_log_message():
    """Checks if an individual log message is recorded."""
    global LOGGER
    global OUT_STREAM

    # clear text stream
    OUT_STREAM.seek(0)
    OUT_STREAM.truncate(0)

    # set input values
    message = "test_log message"
    level = LogLevel.DEBUG

    # call logger
    CommentLogger.info(f"Input: {message}, level {level}")
    LOGGER.log_dbg(message)

    # retrieve output
    output = OUT_STREAM.getvalue()
    # clear stream
    CommentLogger.info(f"Output: '{output}'")

    # format expected output
    expected_output = LOG_MSG_RE_FORMAT.format(level = level, message = message)
    CommentLogger.info(f"Expected output pattern: '{expected_output}'")

    # check output
    assert re.fullmatch(expected_output, 
                        output), f"Received a different logged message than expected. Check the log."

def test_log_footer():
    """Checks the log file footer format."""
    global LOGGER
    global OUT_STREAM

    # format expected output
    expected_output = Logger._LOG_FOOTER.format(ts = r"[:0-9\-\. ]+").replace(".","\\.")
    CommentLogger.info(f"Expected output pattern: {expected_output}")

    # delete logged data so far (clean up for the check)
    OUT_STREAM.seek(0)
    OUT_STREAM.truncate(0)

    del LOGGER # destroy the old object (to write the log file footer) and construct a new one

    # get output
    output = OUT_STREAM.getvalue() # already written when the object was instantiated (test setup)
    CommentLogger.info(f"Output: {output}")

    # check output
    assert re.fullmatch(expected_output,
                        output), "Unexpected log file footer! Check the log."

#endregion
