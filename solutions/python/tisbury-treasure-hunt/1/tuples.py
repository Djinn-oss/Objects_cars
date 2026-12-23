"""Functions to help Azara and Rui locate pirate treasure."""


def get_coordinate(record):
    """Return coordinate value from a tuple containing the treasure name, and treasure coordinate.

    Parameters:
        record (tuple): A (treasure, coordinate) pair.

    Returns:
        str: The extracted map coordinate.
    """
    return record[1]
    pass


def convert_coordinate(coordinate):
    """Split the given coordinate into tuple containing its individual components.

    Parameters:
        coordinate (str): A string map coordinate.

    Returns:
        tuple: The string coordinate split into its individual components.
    """
    return tuple(coordinate)
    pass


def compare_records(azara_record, rui_record):
    """Compare two record types and determine if their coordinates match.

    :param azara_record: tuple - a (treasure, coordinate) pair.
    :param rui_record: tuple - a (location, tuple(coordinate_1, coordinate_2), quadrant) trio.
    :return: bool - do the coordinates match?
    """
    azara_coordinate = azara_record[1]
    rui_coordinate = "".join(rui_record[1])
    
    return azara_coordinate == rui_coordinate



def create_record(azara_record, rui_record):
    """Combine the two records if their coordinates match.

    :param azara_record: tuple - a (treasure, coordinate) pair.
    :param rui_record: tuple - a (location, coordinate, quadrant) trio.
    :return: tuple or str - combined record, or "not a match" if coordinates differ.
    """
    treasure, azara_coord = azara_record
    location, rui_coord, quadrant = rui_record

    if tuple(azara_coord) == rui_coord:
        return (treasure, azara_coord, location, rui_coord, quadrant)

    return "not a match"


def clean_up(combined_record_group):
    """Clean up combined records from Azara and Rui and format a report.

    :param combined_record_group: tuple - everything from both participants.
    :return: str - everything "cleaned", excess coordinates and information are removed.
    """
    report = ""
    for record in combined_record_group:
        # Оставляем первый элемент (индекс 0) и все элементы начиная с третьего (индекс 2:)
        cleaned_record = (record[0],) + record[2:]
        report += f"{cleaned_record}\n"
    return report
