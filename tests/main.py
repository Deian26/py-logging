"""Runs the tests (modules prefixed by 'test_*' or postfixed by '*_test')."""

import pytest

if __name__ == "__main__":
    pytest.main(["-v", 
                 "-s",
                "--log-cli-level=INFO",
                "-o", 
                "log_cli=true"])
