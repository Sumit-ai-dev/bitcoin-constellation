from bip_utils import Bip39MnemonicGenerator, Bip39WordsNum
mnemonic = Bip39MnemonicGenerator().FromWordsNumber(Bip39WordsNum.WORDS_NUM_12)
print(f"Type: {type(mnemonic)}")
print(f"Dir: {dir(mnemonic)}")
try:
    print(f"ToStr: {mnemonic.ToStr()}")
except Exception as e:
    print(f"ToStr failed: {e}")
