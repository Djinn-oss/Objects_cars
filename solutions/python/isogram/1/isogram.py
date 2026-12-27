def is_isogram(phrase):
    phrase = phrase.lower()
    list = []
    
    for words in phrase:
        if not words.isalpha():
            continue
        if words in list:
            return False
        list.append(words)
    return True
    pass