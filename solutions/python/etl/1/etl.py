def transform(legacy_data):
    new_dictation = {}
    for key, value in legacy_data.items():
        for listik in value:
            new_dictation[listik.lower()] = key

    return new_dictation
    pass
