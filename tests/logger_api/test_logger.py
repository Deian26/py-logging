import re
import logging as CommentLogger # used for printing test data
from datetime import datetime

from py_logging import Logger
from py_logging import LogLevel
from py_logging.time_provision.providers.os_time_provider import OsTimeProvider

from ..persistent_stream import PersistentMemoryBuf
from ..conftest import *

LOG_MSG_RE_FORMAT = r"\[....-..-.. ..:..:..\.[0-9]+\]\[[0-9]+\.[0-9]+\] > \[{level}\] {message}\n"

#region tests
def test_log_header():
    """Checks if the log header is written."""

    stream = PersistentMemoryBuf()
    logger = construct_default_logger(stream) # new Logger object created for each test to be able to test constructor and destructor behaviour

    # output
    output = stream.getvalue() # already written when the object was instantiated (test setup)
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

    stream = PersistentMemoryBuf()
    logger = construct_default_logger(stream) # new Logger object created for each test to be able to test constructor and destructor behaviour

    # clear text stream
    stream.seek(0)
    stream.truncate(0)

    # set input values
    message = "test_log message"
    level = LogLevel.DEBUG

    # call logger
    CommentLogger.info(f"Input: {message}, level {level}")
    logger.log_dbg(message)

    # retrieve output
    output = stream.getvalue()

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

    stream = PersistentMemoryBuf()
    logger = construct_default_logger(stream) # new Logger object created for each test to be able to test constructor and destructor behaviour

    # format expected output
    expected_output = Logger._LOG_FOOTER.format(ts = r"[:0-9\-\. ]+").replace(".","\\.")
    CommentLogger.info(f"Expected output pattern: {expected_output}")

    # delete logged data so far (clean up for the check)
    stream.seek(0)
    stream.truncate(0)

    del logger # destroy the old object (to write the log file footer) and construct a new one

    # get output
    output = stream.getvalue() # already written when the object was instantiated (test setup)
    CommentLogger.info(f"Output: {output}")

    # check output
    assert re.fullmatch(expected_output,
                        output), "Unexpected log file footer! Check the log."

#endregion
