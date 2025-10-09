from src import PayHelper
from moccasin.boa_tools import VyperContract

def deploy() -> VyperContract:
    helper: VyperContract = PayHelper.deploy()

def moccasin_main() -> VyperContract:
    return deploy()
