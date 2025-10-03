#!/usr/bin/env python3

from web3 import Web3
import time
import os
import sys
from datetime import datetime

"""
This script scans all storage slots (1-100) of a contract and displays their values.
Useful for understanding contract storage layout and finding important data.
"""

# Load environment variables
RPC = os.getenv('RPC')

# Check if RPC is set
if not RPC:
    print("Error: RPC environment variable is not set!")
    print("Please set your RPC URL in the environment or .env file")
    print("Example: export RPC='https://arb1.arbitrum.io/rpc'")
    sys.exit(1)

# Contract to scan
CONTRACT_ADDRESS = '0x8AfcE00F46938DB8E958FA7f8a1f4626c26242B7'

# Initialize Web3
w3 = Web3(Web3.HTTPProvider(RPC))

# Check connection
if not w3.is_connected():
    print("Error: Could not connect to RPC!")
    sys.exit(1)

print(f"Connected to: {RPC}")
print(f"Current block: {w3.eth.block_number}")
print(f"Scanning contract: {CONTRACT_ADDRESS}")
print("=" * 80)

def scan_storage_slots(contract_address, start_slot=1, end_slot=100):
    """Scan storage slots from start_slot to end_slot"""
    
    print(f"Scanning storage slots {start_slot} to {end_slot}...")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    non_zero_slots = []
    
    for slot in range(start_slot, end_slot + 1):
        try:
            # Get storage at slot
            storage_value = w3.eth.get_storage_at(contract_address, slot)
            
            # Convert to integer
            int_value = int.from_bytes(storage_value, 'big')
            
            # Only show non-zero values
            if int_value != 0:
                non_zero_slots.append({
                    'slot': slot,
                    'hex': storage_value.hex(),
                    'int': int_value,
                    'int_formatted': f"{int_value:,}"
                })
                
                print(f"Slot {slot:3d}: 0x{storage_value.hex():>64} | {int_value:>20,}")
            
            # Small delay to avoid overwhelming the RPC
            time.sleep(0.1)
            
        except Exception as e:
            print(f"Error reading slot {slot}: {e}")
            continue
    
    print("=" * 80)
    print(f"Found {len(non_zero_slots)} non-zero storage slots:")
    
    if non_zero_slots:
        print("\nSummary of non-zero slots:")
        for slot_data in non_zero_slots:
            print(f"  Slot {slot_data['slot']:3d}: {slot_data['int_formatted']}")
    else:
        print("No non-zero values found in the scanned range.")
    
    return non_zero_slots

def scan_specific_slots(contract_address, slots):
    """Scan specific storage slots"""
    
    print(f"Scanning specific slots: {slots}")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    for slot in slots:
        try:
            storage_value = w3.eth.get_storage_at(contract_address, slot)
            int_value = int.from_bytes(storage_value, 'big')
            
            print(f"Slot {slot:3d}: 0x{storage_value.hex():>64} | {int_value:>20,}")
            
        except Exception as e:
            print(f"Error reading slot {slot}: {e}")

def main():
    """Main function"""
    
    print("Storage Slot Scanner")
    print("=" * 80)
    
    # Scan all slots from 1 to 100
    non_zero_slots = scan_storage_slots(CONTRACT_ADDRESS, 1, 100)
    
    # If we found non-zero slots, offer to scan them in detail
    if non_zero_slots:
        print("\n" + "=" * 80)
        print("Would you like to monitor these slots for changes? (y/n)")
        
        # For now, just show the results
        print("\nDetailed view of non-zero slots:")
        for slot_data in non_zero_slots:
            print(f"\nSlot {slot_data['slot']}:")
            print(f"  Hex: 0x{slot_data['hex']}")
            print(f"  Integer: {slot_data['int_formatted']}")
            
            # Try to interpret as address (last 20 bytes)
            if len(slot_data['hex']) >= 40:
                potential_address = '0x' + slot_data['hex'][-40:]
                print(f"  As address: {potential_address}")
            
            # Try to interpret as timestamp (if reasonable)
            if 1000000000 < slot_data['int'] < 2000000000:  # Unix timestamp range
                timestamp = datetime.fromtimestamp(slot_data['int'])
                print(f"  As timestamp: {timestamp}")

if __name__ == "__main__":
    main()
