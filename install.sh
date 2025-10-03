#!/bin/bash

echo "Setting up oracle monitoring environment..."

# Create virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

echo "Installing core dependencies..."

# Core blockchain and contract dependencies
uv pip install vyper
uv pip install titanoboa
uv pip install web3  # Web3.py for blockchain interaction
uv pip install eth-account  # For account handling
uv pip install eth-abi  # For ABI encoding/decoding
uv pip install eth-utils  # Ethereum utilities

echo "Installing data processing dependencies..."

# Data processing and HTTP requests
uv pip install requests  # For RPC calls
uv pip install pandas  # For CSV data processing
uv pip install numpy  # For numerical operations

echo "Installing visualization dependencies..."

# Image processing and charting
uv pip install Pillow  # For PIL image processing
uv pip install matplotlib  # Alternative charting library
uv pip install seaborn  # Enhanced plotting

echo "Installing utility dependencies..."

# Utilities and environment
uv pip install python-dotenv  # For .env file handling
uv pip install click  # For CLI interfaces
uv pip install rich  # For beautiful terminal output

echo "Installing development dependencies..."

# Development and testing
uv pip install pytest  # For testing
uv pip install black  # Code formatting
uv pip install flake8  # Linting

echo "Installation complete!"
