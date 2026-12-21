import string


def is_pangram(sentence: str) -> bool:
    # Получаем множество всех 26 строчных букв английского алфавита
    alphabet = set(string.ascii_lowercase)

    # Приводим входную строку к нижнему регистру и превращаем в множество символов
    sentence_chars = set(sentence.lower())

    # Проверяем, является ли алфавит подмножеством символов предложения
    return alphabet.issubset(sentence_chars)


# Примеры использования:
print(is_pangram("The quick brown fox jumps over the lazy dog."))  # True
print(is_pangram("Hello, world!"))  # False
