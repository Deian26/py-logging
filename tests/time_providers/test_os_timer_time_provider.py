"""Test the OsTimeProvider."""

import time, pytest
import logging as CommentLogger # used for printing test data

from py_logging.time_provision.providers.timer_time_provider import TimerTimeProvider

#region tests
def test_os_timer_time_provider_current_time_ns():
    """Checks if the TimerTimeProvider returns the correct current time."""
    
    time_provider = TimerTimeProvider()
    tolerance_ns = 1000
    sleep_time_ns = 1_000_000_000 # 1s

    time_provider.start()

    time.sleep(sleep_time_ns/1_000_000_000) # seconds

    time_provider_crt_time_ns = time_provider.get_time_ns()

    CommentLogger.info(f"Info: TimerTimeProvider time since start: {time_provider_crt_time_ns} ns, expected : {sleep_time_ns} ns (allowed tolerance: {tolerance_ns} ns)")

    assert time_provider_crt_time_ns-tolerance_ns <= time_provider_crt_time_ns <= time_provider_crt_time_ns+tolerance_ns, f"TimerTimeProvider.get_time_ns() did not return the expected time of {sleep_time_ns} ns within the tolernace of {tolerance_ns} ns!"

def test_os_timer_time_provider_start():
    """Checks if the timer starts."""

    time_provider = TimerTimeProvider()
    sleep_time_ns = 1_000_000_000 # 1s

    time_provider.start()

    time.sleep(sleep_time_ns / 1_000_000_000)

    crt_time_provider_time_ns = time_provider.get_time_ns()

    CommentLogger.info(f"Info: Current time provider time: {crt_time_provider_time_ns} ns (expected: ~{sleep_time_ns} ns)")

    assert crt_time_provider_time_ns, "TimerTimeProvider.start() did not start the timer!"

def test_os_timer_time_provider_stop():
    """Checks if the timer stops."""

    time_provider = TimerTimeProvider()

    time_provider.start()

    time.sleep(1)

    time_provider.stop()

    with pytest.raises(RuntimeError): # exception expected
        time_provider.get_time_ns()


#endregion