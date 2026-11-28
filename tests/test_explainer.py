# tests/test_explainer.py
import os
import sys

# Parent folder-la irundhu imports work aaga
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from explainer import parse_error, explain_error


def test_parse_module_not_found():
    text = "Traceback (most recent call last):\nModuleNotFoundError: No module named 'requests'"
    err_type, message = parse_error(text)
    assert err_type == "ModuleNotFoundError"
    assert message == "No module named 'requests'"


def test_known_error_is_explained():
    result = explain_error("IndexError: list index out of range")
    assert "IndexError" in result
    assert "Fix" in result


def test_unknown_error_returns_none():
    result = explain_error("FooBarError: something")
    assert result is None