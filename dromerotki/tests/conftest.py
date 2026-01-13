import pytest
from script.deploy import deploy

@pytest.fixture
def counter_contract():
    return deploy()

@pytest.fixture
def networks_fork_for_integration_tests():
    """Fixture for fork-based integration tests"""
    return True