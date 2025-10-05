def generate_order(key):
    # Удаляем дубликаты, сортируем и создаем порядок
    unique = []
    for char in key:
        if char not in unique:
            unique.append(char)
    sorted_chars = sorted(unique)
    return [sorted_chars.index(c) for c in unique]

def chunk_text(text, rows, cols):
    # Удаляем пробелы и переводим в верхний регистр
    clean = ''.join(text.split()).upper()
    while len(clean) % (rows * cols) != 0:
        clean += 'X'
    chunks = [clean[i:i+cols] for i in range(0, len(clean), cols)]
    return [chunks[i:i+rows] for i in range(0, len(chunks), rows)]

def transpose(matrix):
    return [''.join(row[i] for row in matrix) for i in range(len(matrix[0]))]

def permute(matrix, order):
    return [matrix[i] for i in order]

def encrypt_double(text, col_key, row_key):
    col_order = generate_order(col_key)
    row_order = generate_order(row_key)
    cols = len(col_order)
    rows = len(row_order)
    blocks = chunk_text(text, rows, cols)
    encrypted = ''
    for block in blocks:
        # Перестановка строк
        permuted_rows = permute(block, row_order)
        # Перестановка столбцов
        transposed = transpose(permuted_rows)
        permuted_cols = permute(transposed, col_order)
        encrypted += ''.join(permuted_cols)
    return encrypted

def decrypt_double(cipher, col_key, row_key):
    col_order = generate_order(col_key)
    row_order = generate_order(row_key)
    cols = len(col_order)
    rows = len(row_order)
    block_size = rows * cols
    inverse_col = [0] * cols
    inverse_row = [0] * rows
    for i, p in enumerate(col_order):
        inverse_col[p] = i
    for i, p in enumerate(row_order):
        inverse_row[p] = i
    blocks = [cipher[i:i+block_size] for i in range(0, len(cipher), block_size)]
    decrypted = ''
    for block in blocks:
        cols_data = [block[i*rows:(i+1)*rows] for i in range(cols)]
        reordered_cols = permute(cols_data, inverse_col)
        rows_data = transpose(reordered_cols)
        reordered_rows = permute(rows_data, inverse_row)
        decrypted += ''.join(reordered_rows)
    return decrypted

# Текст
text = """The artist is the creator of beautiful things. To reveal art and conceal the artist is art's aim. The critic is he who can translate into another manner or a new material his impression of beautiful things. The highest, as the lowest, form of criticism is a mode of autobiography. Those who find ugly meanings in beautiful things are corrupt without being charming. This is a fault. Those who find beautiful meanings in beautiful things are the cultivated. For these there is hope. They are the elect to whom beautiful things mean only Beauty. There is no such thing as a moral or an immoral book. Books are well written, or badly written. That is all. The nineteenth-century dislike of realism is the rage of Caliban seeing his own face in a glass. The nineteenth-century dislike of Romanticism is the rage of Caliban not seeing his own face in a glass. The moral life of man forms part of the subject matter of the artist, but the morality of art consists in the perfect use of an imperfect medium. No artist desires to prove anything. Even things that are true can be proved. No artist has ethical sympathies. An ethical sympathy in an artist is an unpardonable mannerism of style. No artist is ever morbid. The artist can express everything. Thought and language are to the artist instruments of an art. Vice and virtue are to the artist materials for an art. From the point of view of form, the type of all the arts is the art of the musician. From the point of view of feeling, the actor's craft is the type. All art is at once surface and symbol. Those who go beneath the surface do so at their peril. Those who read the symbol do so at their peril. It is the spectator, and not life, that art really mirrors. Diversity of opinion about a work of art shows that the work is new, complex, vital. When critics disagree the artist is in accord with himself. We can forgive a man for making a useful thing as long as he does not admire it. The only excuse for making a useless thing is that one admires it intensely. All art is quite useless."""

# Шифруем
cipher = encrypt_double(text, "SECRET", "CRYPTO")
print("Зашифрованный текст:\n", cipher)

# Дешифруем
original = decrypt_double(cipher, "SECRET", "CRYPTO")
print("\nРасшифрованный текст:\n", original)