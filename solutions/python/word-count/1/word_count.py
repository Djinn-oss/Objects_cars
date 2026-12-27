from collections import Counter
import re


def count_words(sentence):
    # Приводим текст к нижнему регистру для регистронезависимости
    # Ищем последовательности букв/цифр, между которыми может стоять апостроф
    words = re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)*", sentence.lower())

    # Подсчитываем количество вхождений каждого слова
    return dict(Counter(words))




    pass
