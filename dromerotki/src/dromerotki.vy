# @version ^0.4.0
"""
@title Dromerotki - Aerodrome/Velodrome Pool Info Helper
@license MIT
@author rotki (info@rotki.com), yabirgb (yabirg@proton.me)

@notice Queries basic pool information from Aerodrome/Velodrome contracts by pool address
"""

MAX_TOKEN_SYMBOL_LEN: constant(uint256) = 32
MAX_ITERATIONS: public(constant(uint256)) = 30000

struct PoolInfo:
    symbol: String[MAX_TOKEN_SYMBOL_LEN]
    decimals: uint8
    token0: address
    token1: address
    tick_spacing: uint24


interface TokenSugar:
    def safe_decimals(_token: address) -> uint8: view
    def safe_symbol(_token: address) -> String[MAX_TOKEN_SYMBOL_LEN]: view


interface LPHelper:
    def pools(_limit: uint256, _offset: uint256, _to_find: address)\
        -> DynArray[address[4], 1]: view


interface IPoolV3:
    def token0() -> address: view
    def token1() -> address: view
    def tickSpacing() -> uint24: view


interface IPoolV2:
    def token0() -> address: view
    def token1() -> address: view


token_sugar: public(address)
lp_helper: public(address)


@deploy
def __init__(_token_sugar: address, _lp_helper: address):
    """
    @notice Initialize the helper with contract addresses
    @param _token_sugar The token sugar contract address for safe token queries
    @param _lp_helper The LP helper contract address for pool queries
    """
    self.token_sugar = _token_sugar
    self.lp_helper = _lp_helper


@external
@view
def get_pool_info(_pool: address) -> PoolInfo:
    """
    @notice Get pool information including symbol, decimals, tokens, and tick spacing
    @param _pool The pool address to query
    @return PoolInfo struct with pool metadata
    """

    # Get pool symbol and decimals from token sugar
    symbol: String[MAX_TOKEN_SYMBOL_LEN] = staticcall TokenSugar(self.token_sugar).safe_symbol(_pool)
    decimals: uint8 = 18

    # Get token0 and token1 from pool
    token0: address = staticcall IPoolV2(_pool).token0()
    token1: address = staticcall IPoolV2(_pool).token1()

    # Get tick_spacing if this is a CL pool (nfpm is NOT zero address)
    tick_spacing: uint24 = 0
    pool_results: DynArray[address[4], 1] = staticcall LPHelper(self.lp_helper).pools(MAX_ITERATIONS, 0, _pool)

    if len(pool_results) > 0:
        if pool_results[0][3] != empty(address):
            tick_spacing = staticcall IPoolV3(_pool).tickSpacing()
        else:
            decimals = staticcall TokenSugar(self.token_sugar).safe_decimals(_pool)

    return PoolInfo(
        symbol=symbol,
        decimals=decimals,
        token0=token0,
        token1=token1,
        tick_spacing=tick_spacing
    )
