# Real-Time Web3 Security Monitor & Incident Response Node

A production-grade, asynchronous **Off-Chain Security Monitoring Tool** written in Python to track real-time blockchain anomalies and security threshold breaches.

This repository fulfills enterprise-level incident response tracking by actively monitoring a smart contract deployed on the **Ethereum Sepolia Testnet** and instantly piping structured cryptographic alerts directly to a security team's communication hub via webhooks.

---

## 🏗️ DevSecOps Monitoring Architecture

The monitor functions as an independent, lightweight RPC block-listener. Unlike slow frontend indexing layers, it queries the execution layer's block telemetry natively:

```mermaid
graph TD
    %% Define Nodes
    A["🌐 Ethereum Node<br>(Sepolia RPC)"]
    B["🐍 Python Monitor<br>(Virtual Env)"]
    C{"⚖️ Cross Threshold?<br>(e.g., >= 0.001 ETH)"}
    D["🔐 Secure Webhook<br>(Loaded via .env)"]
    E["🚨 Discord Security<br>Alert Channel"]

    %% Connect Nodes
    A -->|Stream Block Transactions| B
    B --> C
    C -->|Yes| D
    D -->|Post JSON Payload| E

    %% Styling Elements
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#fff,stroke:#333,stroke-width:2px
    style D fill:#dfd,stroke:#333,stroke-width:2px
    style E fill:#fdd,stroke:#333,stroke-width:2px
```

---

## 🛠️ Core Engineering Features

- **Asynchronous Block Polling:** Automatically tracks head-of-chain block increments to extract execution tracing arrays within 12 seconds of state transitions.
- **Cryptographic Checksum Enforcement:** Utilizes `EIP-55` address validation loops to prevent lookup data collisions.
- **Byte-Array Encoding Conversions:** Natively decodes raw EVM byte hex strings from incoming JSON-RPC data layers into human-readable endpoints.
- **Production-Grade Operational Security (OpSec):** Implements zero-leak configuration structures using `.env` variables and strict `.gitignore` patterns to prevent exposing sensitive webhook destinations to public registries.

---

## 📝 Configuration & Local Deployment

To run this monitoring node locally under an isolated runtime environment:

### 1. Environment Initialization

Clone the repository, create a localized virtual environment, and install dependencies:

```bash
python -m venv venv
# On Windows Command Prompt:
venv\Scripts\activate
# On Linux/macOS Shell:
source venv/bin/activate

pip install web3 requests python-dotenv
```

### 2. Secure Secret Injection

Create a `.env` file in the root directory to store localized parameter targets:

```text
DISCORD_WEBHOOK_URL=https://discord.com
WATCH_CONTRACT_ADDRESS=0xd95Aa149dA3F50b65cce8DD2A1F742692D9F54d6
```

### 3. Execution Loop Launch

```bash
python monitor.py
```

---

## 🚨 Active Live Alert Sample

When an interacting user addresses the target contract with a value execution matching or exceeding the threshold parameter, the script formats an atomic JSON payload structure. The resulting alert populates the communication terminal instantly:

```text
🚨 SECURITY ALERT: Large Transaction Detected 🚨
────────────────────────────────────────────────
💰 High Deposit Threshold Breached!

Amount:      0.002 ETH
From:        0x0fbc2c9b1c65662cdd969c5466414552833d50a5
Transaction: [View on Etherscan](https://etherscan.io...)
```

---

## 🎯 Architectural Intent

This system works directly in tandem with a smart contract's development cycle. While local frameworks like Foundry and static scanners like Slither protect code **pre-deployment**, this active listener serves as the critical security net **post-deployment**, providing real-time data visibility required to execute on-chain pause mechanisms during live protocol incidents.
