alphabet = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]
def caesar(text, shift, mode):
    result = ""

    # Для decode меняем знак shift
    if mode == "decode":
        shift = -shift

    for char in text:
        if char in alphabet:
            new_index = (alphabet.index(char) + shift) % len(alphabet)
            result += alphabet[new_index]
        else:
            # Символы вне алфавита — пробелы, цифры, знаки — не трогаем
            result += char

    return result


# --- Основная логика программы ---

direction = input("Type 'encode' to encrypt or 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

# Получаем результат
output = caesar(text, shift, direction)

print(f"Here is the {direction}d result: {output}")