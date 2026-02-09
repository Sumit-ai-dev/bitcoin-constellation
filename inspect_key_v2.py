from bip_utils import Bip84, Bip84Coins, Bip39SeedGenerator
seed_bytes = Bip39SeedGenerator("abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about").Generate("")
bip84_ctx = Bip84.FromSeed(seed_bytes, Bip84Coins.BITCOIN)
try:
    print(f"FingerPrint via Bip32Key: {bip84_ctx.PublicKey().Bip32Key().FingerPrint().hex()}")
except Exception as e:
    print(f"Failed: {e}")
