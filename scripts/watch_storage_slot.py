from web3 import Web3
import time
import os
import requests

WEB3_INFURA_API_KEY = os.getenv('WEB3_INFURA_API_KEY')
RPC = os.getenv('RPC')

pool_contract = "0x8AfcE00F46938DB8E958FA7f8a1f4626c26242B7"
dai_oracle_contract = "0x1caaa03653b5af876a3fe2dbba21f316f12077d0"
impl_address = "0xfF877989B27016876b90205A72d0e7308360dc26"


# Initialize Web3
w3 = Web3(Web3.HTTPProvider(RPC))

# w3 = Web3(Web3.HTTPProvider(f'https://arbitrum-mainnet.infura.io/v3/{WEB3_INFURA_API_KEY}'))

'''
PROXY_ADDRESS = '0x7FfeA72a70a3FBDC04018D4D45EC1427122f5641'  # Deine Proxy-Adresse

# Lese Slot 1
impl_slot = w3.eth.get_storage_at(PROXY_ADDRESS, 1)

# Konvertiere zu Adresse (letzte 20 bytes)
impl_address = '0x' + impl_slot[-20:].hex()

# Implementation Address: 0xff877989b27016876b90205a72d0e7308360dc26

print(f"Implementation Address: {impl_address}")
'''

w3 = Web3(Web3.HTTPProvider(RPC))

CONTRACT_ADDRESS = '0xfF877989B27016876b90205A72d0e7308360dc26'  # Implementation-Adresse

try:
    print(f"Calling function 0x679aefce on contract {CONTRACT_ADDRESS}")
    result = w3.eth.call({
        'to': CONTRACT_ADDRESS,
        'data': '0x679aefce'
    })
    
    # Convert result to uint256
    slot = int.from_bytes(result, 'big')
    print(f"Function 0x679aefce returned: {slot}")
    print(f"As Hex: 0x{slot:x}")
    
except Exception as e:
    print(f"Error calling contract function: {e}")
    print("This might be because:")
    print("1. The contract doesn't exist at this address")
    print("2. The function doesn't exist or reverts")
    print("3. The contract is not deployed on this network")
    print("Continuing with storage slot monitoring...")


def watch_on_new_blocks(address, slot):
    """Only check when a new block arrives"""
    
    last_block = w3.eth.block_number
    last_value = w3.eth.get_storage_at(address, slot, last_block)
    
    print(f"Starting at block {last_block}")
    print(f"Initial value: {last_value.hex()}\n")
    
    while True:
        time.sleep(2)  # Check frequently for new blocks
        
        current_block = w3.eth.block_number
        if current_block > last_block:
            # New block! Check storage
            current_value = w3.eth.get_storage_at(address, slot, current_block)
            
            if current_value != last_value:
                print(f"⚠️  STATE CHANGED at block {current_block}!")
                print(f"   Old: {last_value.hex()}")
                print(f"   New: {current_value.hex()}\n")
                last_value = current_value
            
            last_block = current_block

slot = 3
watch_on_new_blocks(pool_contract, slot)

