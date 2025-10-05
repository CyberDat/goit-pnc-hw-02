# ======== Табличний шифр ========
def generate_column_order(key):
    unique = []
    for char in key.upper():
        if char not in unique:
            unique.append(char)
    sorted_chars = sorted(unique)
    return [sorted_chars.index(c) for c in unique]

def encrypt_table(text, key):
    order = generate_column_order(key)
    cols = len(order)
    clean = ''.join(text.split()).upper()
    while len(clean) % cols != 0:
        clean += 'X'
    rows = len(clean) // cols
    matrix = [clean[i*cols:(i+1)*cols] for i in range(rows)]
    encrypted = ''
    for i in sorted(range(cols), key=lambda x: order[x]):
        for row in matrix:
            encrypted += row[i]
    return encrypted

def decrypt_table(cipher, key):
    order = generate_column_order(key)
    cols = len(order)
    rows = len(cipher) // cols
    matrix = [''] * cols
    idx = 0
    for i in sorted(range(cols), key=lambda x: order[x]):
        matrix[i] = cipher[idx:idx+rows]
        idx += rows
    decrypted = ''
    for r in range(rows):
        for c in range(cols):
            decrypted += matrix[c][r]
    return decrypted

# ======== Шифр Віженера ========
def vigenere_encrypt(text, key):
    text = ''.join(text.split()).upper()
    key = key.upper()
    result = ''
    for i, char in enumerate(text):
        shift = ord(key[i % len(key)]) - ord('A')
        result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
    return result

def vigenere_decrypt(cipher, key):
    key = key.upper()
    result = ''
    for i, char in enumerate(cipher):
        shift = ord(key[i % len(key)]) - ord('A')
        result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
    return result

# ======== Комбіноване шифрування ========
def encrypt_combined(text, key):
    step1 = vigenere_encrypt(text, key)
    step2 = encrypt_table(step1, key)
    return step2

def decrypt_combined(cipher, key):
    step1 = decrypt_table(cipher, key)
    step2 = vigenere_decrypt(step1, key)
    return step2

# ======== Приклад використання ========
if __name__ == "__main__":
    text = "CRYPTOGRAPHY IS FUN AND EDUCATIONAL"

    # Рівень 1 — Табличний шифр з ключем "MATRIX"
    key1 = "MATRIX"
    cipher1 = encrypt_table(text, key1)
    original1 = decrypt_table(cipher1, key1)

    print("🔐 Рівень 1 — Табличний шифр")
    print("Зашифровано:", cipher1)
    print("Розшифровано:", original1)

    # Рівень 2 — Віженер + Табличний шифр з ключем "CRYPTO"
    key2 = "CRYPTO"
    cipher2 = encrypt_combined(text, key2)
    original2 = decrypt_combined(cipher2, key2)

    print("\n🧠 Рівень 2 — Віженер + Табличний шифр")
    print("Зашифровано:", cipher2)
    print("Розшифровано:", original2)