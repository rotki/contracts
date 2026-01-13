import pytest
from script.deploy import deploy

POOL_ADDRESS = "0x904f14F9ED81d0b0a40D8169B28592aac5687158"
POOL_ADDRESS_2 = "0x3241738149B24C9164dA14Fa2040159FFC6Dd237"


@pytest.mark.requires_network
def test_get_pool_info_live_chain(networks_fork_for_integration_tests):
    """Test querying pool info from actual chain"""
    # Deploy the helper contract with live chain addresses
    helper = deploy()

    # Query pool information
    pool_info = helper.get_pool_info(POOL_ADDRESS)

    # Unpack tuple: (symbol, decimals, token0, token1, tick_spacing)
    symbol, decimals, token0, token1, tick_spacing = pool_info

    # Verify we got valid responses
    print(f"\nPool Info for {POOL_ADDRESS}:")
    print(f"  Symbol: {symbol}")
    print(f"  Decimals: {decimals}")
    print(f"  Token0: {token0}")
    print(f"  Token1: {token1}")
    print(f"  Tick Spacing: {tick_spacing}")

    # Assertions
    assert decimals == 18
    assert symbol == "sAMMV2-opxveVELO/VELO", "Symbol should not be empty"
    assert token0 == "0x46f21fDa29F1339e0aB543763FF683D399e393eC", "Token0 should be valid address"
    assert token1 == "0x9560e827aF36c94D2Ac33a39bCE1Fe78631088Db", "Token1 should be valid address"
    # tick_spacing can be 0 for V2 pools, but should exist
    assert tick_spacing == 0, "Tick spacing should be set"


@pytest.mark.requires_network
def test_get_pool_info_tokens_different(networks_fork_for_integration_tests):
    """Test that token0 and token1 are different addresses"""
    helper = deploy()
    pool_info = helper.get_pool_info(POOL_ADDRESS)

    # Unpack tuple: (symbol, decimals, token0, token1, tick_spacing)
    symbol, decimals, token0, token1, tick_spacing = pool_info

    assert token0 != token1, "Token0 and Token1 should be different addresses"


@pytest.mark.requires_network
def test_get_pool_info_second_pool(networks_fork_for_integration_tests):
    """Test querying second pool info"""
    helper = deploy()
    pool_info = helper.get_pool_info(POOL_ADDRESS_2)

    # Unpack tuple: (symbol, decimals, token0, token1, tick_spacing)
    symbol, decimals, token0, token1, tick_spacing = pool_info

    print(f"\nPool Info for {POOL_ADDRESS_2}:")
    print(f"  Symbol: {symbol}")
    print(f"  Decimals: {decimals}")
    print(f"  Token0: {token0}")
    print(f"  Token1: {token1}")
    print(f"  Tick Spacing: {tick_spacing}")

    # Assertions
    assert decimals > 0, "Decimals should be greater than 0"
    assert token0 != token1, "Token0 and Token1 should be different"
