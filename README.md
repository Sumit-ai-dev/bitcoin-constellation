# Bitcoin Constellation 🌌

**A Python-based HD Wallet Explorer built for Summer of Bitcoin 2025.**

Created by **Sumit Das**.

## 🚀 Features
- **BIP-39 Mnemonic Generator**: Create cryptographically secure 12/24 word seeds.
- **BIP-32 Key Visualization**: visualize your Master Private/Public keys and Binary Seed.
- **Multi-Standard Support**:
  - **Native SegWit** (BIP-84) - `bc1q...`
  - **Taproot** (BIP-86) - `bc1p...`
  - **Legacy** (BIP-44) - `1...`

## 🛠️ Tech Stack
- **Python 3.10+**
- **Streamlit** (UI)
- **bip_utils** (Cryptography)

## 🏃‍♂️ How to Run

1. Clone the repo
   ```bash
   git clone https://github.com/Sumit-ai-dev/bitcoin-constellation.git
   cd bitcoin-constellation
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app
   ```bash
   streamlit run main.py
   ```

## 📜 License
MIT
