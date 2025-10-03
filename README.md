# Storage Slot Scanner

A Python tool for scanning and monitoring Ethereum contract storage slots. This project provides utilities to inspect contract storage layouts and watch for changes in specific storage slots.

## Features

- **Storage Slot Scanning**: Scan contract storage slots (1-100) and display non-zero values
- **Real-time Monitoring**: Watch specific storage slots for changes on new blocks
- **Contract Analysis**: Analyze storage layout and interpret data types
- **Multiple Network Support**: Works with any Ethereum-compatible RPC endpoint
- **Detailed Output**: Shows hex values, integers, and potential data interpretations

## Project Structure

```
scan_storag_slot/
├── README.md                    # This file
├── env.example                  # Environment variables template
├── install.sh                   # Installation script
└── scripts/
    ├── scan_storage_slots.py    # Main storage scanner
    └── whatch_storage_slot.py   # Real-time storage monitor
```

## Installation

### Prerequisites

- Python 3.8+
- `uv` package manager (recommended) or `pip`

### Quick Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd scan_storag_slot
   ```

2. **Run the installation script**:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```

3. **Set up environment variables**:
   ```bash
   cp env.example .env
   # Edit .env with your RPC endpoint
   source .env
   ```

### Manual Installation

If you prefer manual setup:

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install web3 eth-account eth-abi eth-utils requests pandas numpy
pip install python-dotenv click rich pytest black flake8
```

## Configuration

### Environment Variables

Create a `.env` file based on `env.example`:

```bash
# Required: Your RPC endpoint
export RPC="https://arb-mainnet.g.alchemy.com/v2/your-api-key"

# Optional: Infura API key (alternative to RPC)
export WEB3_INFURA_API_KEY="your-infura-key"
```

### Supported Networks

- Arbitrum One
- Ethereum Mainnet
- Any EVM-compatible network

## Usage

### 1. Storage Slot Scanner

Scan all storage slots (1-100) of a contract:

```bash
python scripts/scan_storage_slots.py
```

**Features**:
- Scans slots 1-100 by default
- Shows only non-zero values
- Displays hex and integer representations
- Attempts to interpret data as addresses or timestamps
- Includes rate limiting to avoid RPC limits

**Example Output**:
```
Storage Slot Scanner
================================================================================
Connected to: https://arb-mainnet.g.alchemy.com/v2/...
Current block: 12345678
Scanning contract: 0x8AfcE00F46938DB8E958FA7f8a1f4626c26242B7
================================================================================
Scanning storage slots 1 to 100...
Timestamp: 2024-01-15 14:30:25
================================================================================
Slot   3: 0x0000000000000000000000000000000000000000000000000000000000000001 |                    1
Slot   5: 0x0000000000000000000000000000000000000000000000000000000000000002 |                    2
================================================================================
Found 2 non-zero storage slots:
```

### 2. Real-time Storage Monitor

Monitor specific storage slots for changes:

```bash
python scripts/whatch_storage_slot.py
```

**Features**:
- Monitors storage slot 3 by default
- Only checks on new blocks (efficient)
- Real-time change detection
- Shows old and new values

**Example Output**:
```
Calling function 0x679aefce on contract 0xfF877989B27016876b90205A72d0e7308360dc26
Starting at block 12345678
Initial value: 0x0000000000000000000000000000000000000000000000000000000000000001

⚠️  STATE CHANGED at block 12345679!
   Old: 0x0000000000000000000000000000000000000000000000000000000000000001
   New: 0x0000000000000000000000000000000000000000000000000000000000000002
```

## Configuration Options

### Contract Addresses

The scripts are pre-configured to monitor specific contracts:

- **Pool Contract**: `0x8AfcE00F46938DB8E958FA7f8a1f4626c26242B7`
- **Implementation Address**: `0xfF877989B27016876b90205A72d0e7308360dc26`
- **DAI Oracle**: `0x1caaa03653b5af876a3fe2dbba21f316f12077d0`

To monitor different contracts, edit the contract addresses in the respective script files.

### Customization

- **Slot Range**: Modify `start_slot` and `end_slot` parameters in `scan_storage_slots.py`
- **Monitoring Slot**: Change the `slot` variable in `whatch_storage_slot.py`
- **Check Interval**: Adjust the `time.sleep()` value for different monitoring frequencies

## Development

### Adding New Features

1. **New Scanner Types**: Add functions to `scan_storage_slots.py`
2. **Custom Interpreters**: Extend the data interpretation logic
3. **Additional Networks**: Add network-specific configurations
4. **Export Formats**: Add CSV/JSON export capabilities

## Troubleshooting

### Common Issues

1. **RPC Connection Failed**:
   - Verify your RPC endpoint is correct
   - Check if the endpoint requires authentication
   - Ensure you have sufficient rate limits

2. **No Storage Values Found**:
   - Verify the contract address is correct
   - Check if the contract is deployed on the current network
   - Try scanning a different slot range

3. **Rate Limiting**:
   - The scripts include built-in delays
   - For high-frequency monitoring, consider using a dedicated RPC provider
   - Adjust `time.sleep()` values if needed

### Debug Mode

Enable verbose output by modifying the scripts:

```python
# Add debug prints
print(f"Debug: Checking slot {slot} at block {current_block}")
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

This project is open source. Please check the license file for details.

## Support

For issues and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the code comments for implementation details

---

**Note**: This tool is designed for educational and analysis purposes. Always verify contract addresses and be mindful of RPC rate limits when monitoring live networks.
