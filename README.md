# Bitcoin Constellation 🌌

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://bitcoin-constellation-yzztrcknhqqenw29wtjymd.streamlit.app)

**Bitcoin Constellation** is a powerful, interactive tool for developers and enthusiasts to verify and visualize Bitcoin's cryptographic primitives.

Whether you're learning about **BIP-39** seed phrases, debugging **BIP-32** derivation paths, or checking **Native SegWit (BIP-84)** addresses, this tool gives you a "verifier's-eye view" of the blockchain.

---

## 🚀 Key Features

*   **🔐 BIP-39 Mnemonic Generator**
    *   Generate cryptographically secure 12 or 24-word seed phrases.
    *   Visualize entropy and checksums.

*   **🌳 BIP-32 HD Wallet Visualization**
    *   See how your Mnemonics turn into a **Binary Seed**.
    *   Inspect your **Master Private Key (xprv)** and **Master Public Key (xpub)**.
    *   View your **Master Fingerprint** for wallet verification.

*   **📍 Multi-Standard Address Derivation**
    *   **Native SegWit (BIP-84)**: Modern, efficient `bc1q...` addresses.
    *   **Taproot (BIP-86)**: The latest standard `bc1p...` for privacy and smart contracts.
    *   **Legacy (BIP-44)**: Classic `1...` addresses for compatibility.
    *   **Nested SegWit (BIP-49)**: Backward compatible `3...` addresses.

## 🛠️ Tech Stack

*   **Python 3.10+**: Core logic.
*   **[Streamlit](https://streamlit.io/)**: Interactive frontend.
*   **[bip_utils](https://github.com/ebellocchia/bip_utils)**: Professional-grade Bitcoin cryptography library.

## 🏃‍♂️ Local Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/Sumit-ai-dev/bitcoin-constellation.git
    cd bitcoin-constellation
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**
    ```bash
    streamlit run main.py
    ```

## 📜 License

MIT License. Free to use for educational and development purposes.

---

*Built with 🧡 by **Sumit Das**.*
