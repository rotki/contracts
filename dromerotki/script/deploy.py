from src import dromerotki
from moccasin.boa_tools import VyperContract
import os

# Chain ID to config mapping
CHAIN_CONFIG = {
    10: {  # Optimism
        "token_sugar": "0xe0F4c95F2142a51bbC1b67f2e85A6Bf3DE635660",
        "lp_helper": "0xF313D54f514A810387D77b7Cc20a98ADd5f891f7",
        "name": "optimism",
    },
    8453: {  # Base
        "token_sugar": "0x4287f7A63f1e1eAE6Ee4F86A38c7f21f3d0Ac529",
        "lp_helper": "0x020E4f727F4e7F499a8b1667Fa737D87e48c5992",
        "name": "base",
    },
}


def get_chain_config() -> dict:
    """Get configuration for the current network"""
    try:
        import boa
        chain_id = boa.env.evm.state.block.chain_id
    except Exception:
        # Fallback: assume local testing
        return CHAIN_CONFIG[10]  # Default to Optimism config
    
    if chain_id not in CHAIN_CONFIG:
        raise ValueError(f"Unsupported chain ID: {chain_id}. Supported chains: {list(CHAIN_CONFIG.keys())}")
    
    return CHAIN_CONFIG[chain_id]


def deploy() -> VyperContract:
    config = get_chain_config()

    print(f"Deploying AerodomeHelper on {config['name']}...")
    print(f"Token Sugar: {config['token_sugar']}")
    print(f"LP Helper: {config['lp_helper']}")

    helper: VyperContract = dromerotki.deploy(
        config["token_sugar"],
        config["lp_helper"]
    )

    print(f"AerodomeHelper deployed at: {helper.address}")
    return helper


def moccasin_main() -> VyperContract:
    return deploy()
