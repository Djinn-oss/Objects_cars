def leap_year(year):
    if(year % 100 == 0):
        if(year % 400 == 0):
            return  True
        return False
    else:
        if(year % 4 == 0):
            return True
        return False
    pass
