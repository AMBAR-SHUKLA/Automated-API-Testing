"""
conftest.py - Shared pytest fixtures available across all test files.
"""

import pytest
from src.api_client import APIClient


@pytest.fixture(scope="session")
def api_client():
    """Reusable API client for all tests."""
    return APIClient()


@pytest.fixture(scope="session")
def sample_post_id():
    """A known post ID used across functional and regression tests."""
    return 1


@pytest.fixture(scope="session")
def sample_user_id():
    """A known user ID used across tests."""
    return 1
