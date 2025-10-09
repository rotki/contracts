import boa
from boa.network import NetworkEnv
from boa.util.abi import Address
import pytest

GNOSIS_RPC = "https://rpc.gnosischain.com"


@pytest.fixture(scope="function")
def gnosis_fork():
    """Fork Gnosis chain for testing"""
    with boa.swap_env(NetworkEnv(GNOSIS_RPC)):
        boa.fork(GNOSIS_RPC, allow_dirty=True)
        yield

@pytest.fixture(scope="function")
def pay_helper(gnosis_fork):
    """Deploy PayHelper contract on Gnosis fork"""
    contract = boa.load("src/PayHelper.vy")
    return contract


def test_get_admins(pay_helper):
    assert pay_helper.get_admins([
        '0xaCFEb570426e260Eb930971FE528c8014f1002a0',  # gnosis pay
        '0xc37b40ABdB939635068d3c5f13E7faF686F03B65',  # EOA
        '0x849D52316331967b6fF1198e5E32A0eB168D039d',  # normal safe
        '0x69Aac619834e85250ff06a0F92d5C098E0246B8f',  # other gnosis pay safe with only one admin
    ]) == [
        [Address('0x37f18A82493cdF80675fF01e58c1A1b39637cf50'), Address('0xc37b40ABdB939635068d3c5f13E7faF686F03B65')],
        [],
        [],
        [Address('0xCed2C32555d82c798192a78096d44FFc0fBF0868')],
    ]