import os
import time
import requests
from web3 import Web3
from dotenv import load_dotenv

load_dotenv()

DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL")
WATCH_ADDRESS = os.getenv("WATCH_CONTRACT_ADDRESS")

# Sepolia RPC
RPC_URL = os.getenv("RPC_URL")

# Threshold 0.001 ETH in wei
THRESHOLD_WEI = 1000000000000000


w3 = Web3(Web3.HTTPProvider(RPC_URL))
target_address = w3.to_checksum_address(WATCH_ADDRESS.lower())

def send_discord_alert(tx_hash, from_addr, value_wei, alert_type):
    value_eth = w3.from_wei(value_wei, 'ether')
    
    # Simple formatting for the message
    data = {
        "content": "🚨 **SECURITY ALERT: Large Transaction Detected** 🚨",
        "embeds": [{
            "title": f"{alert_type} Threshold Breached!",
            "color": 15548997, 
            "fields": [
                {"name": "Amount", "value": f"{value_eth} ETH", "inline": True},
                {"name": "From", "value": f"`{from_addr}`", "inline": False},
                {"name": "Transaction", "value": f"[View on Etherscan](https://etherscan.io{tx_hash})", "inline": False}
            ]
        }]
    }
    requests.post(DISCORD_WEBHOOK, json=data)
    print(f"Alert sent for tx: {tx_hash}")

def monitor():
    print(f"Monitoring {target_address} on Sepolia...")
    print("Press Ctrl+C to stop.")
    
    # Start checking from the current block
    last_checked_block = w3.eth.block_number

    while True:
        try:
            current_block = w3.eth.block_number
            
            # when a new block is mined, check it
            if current_block > last_checked_block:
                print(f"Scanning block {current_block}...")
                
                # Get block with full transactions
                block = w3.eth.get_block(current_block, full_transactions=True)
                
                for tx in block.transactions:
                    # CHECK: Incoming Deposits > 0.001 ETH
                    if tx['to'] == target_address and tx['value'] >= THRESHOLD_WEI:
                        send_discord_alert(tx['hash'].hex(), tx['from'], tx['value'], "High Deposit")
                        
                last_checked_block = current_block
            
            time.sleep(12) 
            
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    monitor()
