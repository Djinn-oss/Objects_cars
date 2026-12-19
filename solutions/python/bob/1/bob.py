def response(hey_bob):
    # Убираем лишние пробелы в начале и в конце строки
    cleaned = hey_bob.strip()
    
    # Проверяем на молчание (пустая строка после очистки от пробелов)
    if not cleaned:
        return "Fine. Be that way!"
    
    # Проверяем, является ли фраза вопросом (заканчивается на '?')
    is_question = cleaned.endswith("?")
    # Проверяем, является ли фраза криком (есть буквы, и все они заглавные)
    is_yelling = cleaned.isupper()
    
    if is_question and is_yelling:
        return "Calm down, I know what I'm doing!"
    elif is_yelling:
        return "Whoa, chill out!"
    elif is_question:
        return "Sure."
    else:
        return "Whatever."
