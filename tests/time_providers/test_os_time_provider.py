"""Test the OsTimeProvider."""

import re, time
import logging as CommentLogger # used for printing test data

from py_logging.time_provision.providers.os_time_provider import OsTimeProvider

#region tests
def test_os_time_provider_current_time_ns():
    """Checks if the OsTimeProvider returns the correct current time."""
    
    time_provider = OsTimeProvider()
    tolerance_ns = 5000

    crt_time_ns = time.time_ns()
    os_time_provider_time_ns = time_provider.get_time_ns() 
    CommentLogger.info(f"Info: Current OS time: {crt_time_ns} ns, OsTimeProvider time: {os_time_provider_time_ns} ns (allowed tolerance: {tolerance_ns} ns)")

    assert crt_time_ns-tolerance_ns <= os_time_provider_time_ns <= crt_time_ns+tolerance_ns, f"OsTimeProvider.get_time_ns() did not return the current OS time in ns within the tolernace of {tolerance_ns} ns!"

#endregion