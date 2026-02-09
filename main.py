import streamlit as st
import pandas as pd
from bip_utils import (
    Bip39MnemonicGenerator, Bip39SeedGenerator, Bip39WordsNum, Bip39Languages,
    Bip44, Bip44Coins, Bip44Changes,
    Bip49, Bip49Coins,
    Bip84, Bip84Coins,
    Bip86, Bip86Coins
)

# Page Config
st.set_page_config(
    page_title="Bitcoin Constellation",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Constellation" Theme
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    .stButton>button {
        background-color: #F7931A;
        color: white;
        border-radius: 5px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #E08209;
    }
    h1, h2, h3, h4 {
        color: #F7931A !important;
    }
    .stCode {
        background-color: #1E1E1E !important;
    }
    .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Title and Intro
st.title("🌌 Bitcoin Constellation")
st.caption("verifiers-eye-view of the blockchain • **Summer of Bitcoin Edition**")
st.markdown("### HD Wallet Explorer & Visualizer")
st.markdown("""
This tool visualizes how **Hierarchical Deterministic (HD) Wallets** work under the hood, 
following standards **BIP-39** (Mnemonic), **BIP-32** (Derivation), and **BIP-84** (Native SegWit).
""")

# Sidebar
st.sidebar.header("⚙️ Wallet Configuration")
strength_bits = st.sidebar.select_slider(
    "Entropy Strength (Bits)",
    options=[128, 256],
    value=128,
    format_func=lambda x: f"{x} bits ({12 if x == 128 else 24} words)"
)

passphrase = st.sidebar.text_input("Passphrase (Optional)", type="password")

# --- Logic ---

if 'mnemonic' not in st.session_state:
    # Initial generation
    words_num = Bip39WordsNum.WORDS_NUM_12 if strength_bits == 128 else Bip39WordsNum.WORDS_NUM_24
    st.session_state.mnemonic = Bip39MnemonicGenerator().FromWordsNumber(words_num)

col1, col2 = st.columns([1, 3])

with col1:
    if st.button("Generate New Wallet 🎲"):
        words_num = Bip39WordsNum.WORDS_NUM_12 if strength_bits == 128 else Bip39WordsNum.WORDS_NUM_24
        st.session_state.mnemonic = Bip39MnemonicGenerator().FromWordsNumber(words_num)
        st.success("New Seed Generated!")

# Wallet Initialization
mnemonic = st.session_state.mnemonic
seed_bytes = Bip39SeedGenerator(mnemonic).Generate(passphrase)

# --- Visualization ---

st.divider()

# 1. Mnemonic Section
st.subheader("1. BIP-39 Mnemonic Phrase")
st.info("⚠️ **SECRET:** This is the human-readable backup of your wallet. Never share this!")

# Display Mnemonic as Cards
words = mnemonic.ToStr().split() # bip_utils mnemonic object to string
cols = st.columns(4 if len(words) == 12 else 6)
for i, word in enumerate(words):
    with cols[i % (4 if len(words) == 12 else 6)]:
        st.markdown(f"**{i+1}.** `{word}`")

st.divider()

# 2. Seed & Root Keys
st.subheader("2. Root Keys (BIP-32)")
st.markdown("The mnemonic is hashed (PBKDF2) to create a **Binary Seed**.")

col_seed, col_root = st.columns(2)

with col_seed:
    st.markdown("#### Binary Seed (Hex)")
    st.code(seed_bytes.hex(), language="text")

# Initialize BIP84 (Native SegWit) wrapper
bip84_ctx = Bip84.FromSeed(seed_bytes, Bip84Coins.BITCOIN)

with col_root:
    st.markdown("#### Master Fingerprint")
    # Getting fingerprint from the master key
    st.code(str(bip84_ctx.PublicKey().Bip32Key().FingerPrint()), language="text")

st.markdown("#### Extended Master Keys (BIP-84 / zprv / zpub)")
root_xprv = bip84_ctx.PrivateKey().ToExtended()
root_xpub = bip84_ctx.PublicKey().ToExtended()

tab_xprv, tab_xpub = st.tabs(["🔴 zprv (Private)", "🟢 zpub (Public)"])
with tab_xprv:
    st.warning("Contains ALL private keys. Grants full control.")
    st.code(root_xprv)
with tab_xpub:
    st.success("Can generate all addresses but NO private keys. Safe for watch-only wallets.")
    st.code(root_xpub)

st.divider()

# 3. Derivation Paths
st.subheader("3. Address Derivation")
st.markdown("Explore different Bitcoin address standards.")

deriv_type = st.selectbox(
    "Select Address Type",
    ["Native SegWit (BIP-84)", "Legacy (BIP-44)", "Nested SegWit (BIP-49)", "Taproot (BIP-86)"],
    index=0
)

address_data = []

# Configure context based on selection
if "BIP-84" in deriv_type:
    bip_ctx_cls = Bip84
    coin_type = Bip84Coins.BITCOIN
    path_prefix = "m/84'/0'/0'/0"
    st.markdown(f"Deriving addresses from path `{path_prefix}/{{index}}` (starts with `bc1q`)")
elif "BIP-44" in deriv_type:
    bip_ctx_cls = Bip44
    coin_type = Bip44Coins.BITCOIN
    path_prefix = "m/44'/0'/0'/0"
    st.markdown(f"Deriving addresses from path `{path_prefix}/{{index}}` (starts with `1`)")
elif "BIP-49" in deriv_type:
    bip_ctx_cls = Bip49
    coin_type = Bip49Coins.BITCOIN
    path_prefix = "m/49'/0'/0'/0"
    st.markdown(f"Deriving addresses from path `{path_prefix}/{{index}}` (starts with `3`)")
elif "BIP-86" in deriv_type:
    bip_ctx_cls = Bip86
    coin_type = Bip86Coins.BITCOIN
    path_prefix = "m/86'/0'/0'/0"
    st.markdown(f"Deriving addresses from path `{path_prefix}/{{index}}` (starts with `bc1p`)")

bip_root = bip_ctx_cls.FromSeed(seed_bytes, coin_type)

# Derive account 0, change 0 (external)
bip_acc = bip_root.Purpose().Coin().Account(0).Change(Bip44Changes.CHAIN_EXT)

for i in range(5):
    bip_addr = bip_acc.AddressIndex(i)
    
    address_data.append({
        "Index": f"#{i}",
        "Path": f"{path_prefix}/{i}",
        "Address": bip_addr.PublicKey().ToAddress(),
        "Public Key": bip_addr.PublicKey().RawCompressed().ToHex(),
        "WIF (Private Key)": bip_addr.PrivateKey().ToWif()
    })

st.dataframe(
    address_data, 
    column_config={
        "WIF (Private Key)": st.column_config.TextColumn("WIF (Private Key)", help="Wallet Import Format - Don't share!"),
        "Public Key": st.column_config.TextColumn("Public Key", width="medium"),
    },
    use_container_width=True
)

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888;">
    <p>Built with 🧡 by <b>Sumit Das</b> for <b>Summer of Bitcoin 2025</b></p>
    <p><i>"Vires in Numeris"</i></p>
</div>
""", unsafe_allow_html=True)
