# pragma version ^0.4.3
"""
@title GnosisPay Helper
@author Rotki Solutions GmbH - Yabir Benchakhtir (git@yabirgb.com)
@license MIT
@notice This contract allows to query the current admins of a GnosisPay safe.
@dev The logic access the delay module and query its modules to obtain the admins.
"""

MULTICALL_ADDR: constant(address) = 0xcA11bde05977b3631167028862bE2a173976CA11
GNOSIS_PAY_ADMIN_ADDR: constant(address) = 0x0000000000000000000000000000000000000002
FIRST_PAGE_SELECTOR: constant(address) = 0x0000000000000000000000000000000000000001

struct Call:
    target: address
    callData: Bytes[4096]

struct MulticallResult:
    success: bool
    returnData: Bytes[4096]

interface Multicall3:
    def tryAggregate(requireSuccess: bool, calls: DynArray[Call, 64]) -> DynArray[MulticallResult, 64]: view
    def aggregate(calls: DynArray[Call, 64]) -> (uint256, DynArray[Bytes[4096], 64]): view

interface Safe:
    def getModulesPaginated(start: address, pageSize: uint256) -> DynArray[address, 64]: view

@external
@view
def get_admins(addresses: DynArray[address, 64]) -> DynArray[DynArray[address, 64], 64]:
    """
    Returns the first 64 admin addresses for a gnosis pay safe contract
    """
    selector: Bytes[4] = method_id("getOwners()")

    calls: DynArray[Call, 64] = []
    for s: address in addresses:
        call: Call = Call(target=s, callData=selector)
        calls.append(call)

    output: DynArray[DynArray[address, 64], 64] = []
    results: DynArray[MulticallResult, 64] = staticcall Multicall3(MULTICALL_ADDR).tryAggregate(False, calls)

    for i:uint256 in range(len(results), bound=64):
        r: MulticallResult = results[i]
        admins: DynArray[address, 64] = []

        if r.success and len(r.returnData) >= 64:
            # r.returnData is ABI-encoded dynamic array:
            # 0x00..20 offset | 0x00..20    ``length | addresses[...]
            # slice(36, len) to skip first 64 bytes (offset + length)
            # Each address = rightmost 20 bytes of 32-byte slot
            arr_len: uint256 = convert(slice(r.returnData, 32, 32), uint256)
            for j:uint256 in range(64):
                if j >= arr_len:
                    break
                # start = 64 (offset + len) + 32*j
                data_start: uint256 = 64 + (j * 32)
                slot: Bytes[32] = slice(r.returnData, data_start, 32)
                addr: address = convert(slice(slot, 12, 20), address)
                if addr != GNOSIS_PAY_ADMIN_ADDR:
                    continue

                modules: DynArray[address, 64] = staticcall Safe(addresses[i]).getModulesPaginated(FIRST_PAGE_SELECTOR, 64)
                admins = staticcall Safe(modules[0]).getModulesPaginated(FIRST_PAGE_SELECTOR, 64)

        output.append(admins)

    return output

