def rotate(text, key):
    new_list = []
    listik = 'abcdefghijklmnopqrstuvwxyz'  # 1. Убрали квадратные скобки, теперь это строка из 26 букв

    for gg in text:
        if not gg.isalpha():              # 2. Если это пробел, цифра или знак препинания — оставляем как есть
            new_list.append(gg)
            continue

        for i in range(26):               # 3. Индексы в Python идут от 0 до 25 (а не от 1 до 26)
            if listik[i] == gg.lower():   # Сравниваем в нижнем регистре, чтобы находить и заглавные буквы
                new_char = listik[(i + key) % 26]  # 4. % 26 не даёт вылететь за пределы алфавита

                if gg.isupper():          # Если исходная буква была большой — делаем новую тоже большой
                    new_char = new_char.upper()

                new_list.append(new_char)
                break

    return "".join(new_list)              # 5. Склеиваем список символов обратно в строку