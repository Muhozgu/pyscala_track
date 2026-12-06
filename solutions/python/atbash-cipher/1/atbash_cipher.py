def encode(plain_text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    reversed_alphabet = alphabet[::-1]

    translation = str.maketrans(alphabet, reversed_alphabet)

    # Keep only letters and numbers, then encode
    encoded = "".join(
        char for char in plain_text.lower()
        if char.isalnum()
    ).translate(translation)

    # Group into chunks of 5 characters
    return " ".join(
        encoded[i:i + 5]
        for i in range(0, len(encoded), 5)
    )


def decode(ciphered_text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    reversed_alphabet = alphabet[::-1]

    translation = str.maketrans(reversed_alphabet, alphabet)

    # Remove spaces and decode
    return "".join(
        char for char in ciphered_text.lower()
        if char.isalnum()
    ).translate(translation)