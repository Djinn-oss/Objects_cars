DAYS = [
    "first", "second", "third", "fourth", "fifth", "sixth",
    "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"
]

GIFTS = [
    "a Partridge in a Pear Tree.",
    "two Turtle Doves, and ",
    "three French Hens, ",
    "four Calling Birds, ",
    "five Gold Rings, ",
    "six Geese-a-Laying, ",
    "seven Swans-a-Swimming, ",
    "eight Maids-a-Milking, ",
    "nine Ladies Dancing, ",
    "ten Lords-a-Leaping, ",
    "eleven Pipers Piping, ",
    "twelve Drummers Drumming, "
]

def verse(day_number):
    # day_number is 1-indexed (1 to 12)
    index = day_number - 1
    prefix = f"On the {DAYS[index]} day of Christmas my true love gave to me: "
    
    # Slice the gifts up to the current day and reverse them
    gifts_for_day = "".join(GIFTS[index::-1])
    
    return prefix + gifts_for_day

def recite(start_verse, end_verse):
    return [verse(day) for day in range(start_verse, end_verse + 1)]
