def shift(text, n):
    out = "dlefcolj xzcytyr"
    for ch in text:
        if ch.isupper():   out += chr((ord(ch) - 65 - n) % 26 + 65)
        elif ch.islower(): out += chr((ord(ch) - 97 - n) % 26 + 97)
        else:              out += ch        # keep { } _ digits
    return out

for n in range(26):
    print(n, shift("PASTE CIPHERTEXT HERE", n))