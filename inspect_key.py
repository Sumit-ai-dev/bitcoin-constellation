from bip_utils import Bip84, Bip84Coins, Bip39SeedGenerator
seed_bytes = Bip39SeedGenerator("abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about").Generate("")
bip84_ctx = Bip84.FromSeed(seed_bytes, Bip84Coins.BITCOIN)
pub_key = bip84_ctx.PublicKey()
print(f"Type: {type(pub_key)}")
print(f"Dir: {dir(pub_key)}")
try:
    print(f"FingerPrint: {pub_key.FingerPrint().hex()}")
except AttributeError:
    print("FingerPrint failed")
try:
    # bip_utils usually uses ToExtended() or RawCompressed()
    # Checking for common fingerprint methods
    pass
except Exception as e:
    print(f"Error: {e}")
