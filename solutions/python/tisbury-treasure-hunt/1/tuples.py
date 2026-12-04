"""Functions to help Azara and Rui locate pirate treasure."""


def get_coordinate(record):
    """Return coordinate value from a tuple containing the treasure name, and treasure coordinate.

    Parameters:
        record (tuple): A (treasure, coordinate) pair.

    Returns:
        str: The extracted map coordinate.
    """
    # Return `coordinate` using index
    return record[1]


def convert_coordinate(coordinate):
    """Split the given coordinate into tuple containing its individual components.

    Parameters:
        coordinate (str): A string map coordinate.

    Returns:
        tuple: The string coordinate split into its individual components.
    """
    # Turn string to tuple
    return tuple(coordinate)


def compare_records(azara_record, rui_record):
    """Compare two record types and determine if their coordinates match.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, tuple(coordinate_1, coordinate_2), quadrant) trio.

    Returns:
        bool: Do the coordinates match?
    """
    # Pull the coordinate out of azara_record. It's a string like "4B", and you did this in task 1.
    coordinate = get_coordinate(azara_record)
    # Convert it into the same form Rui uses. You did this in task 2.
    new_coordinate = convert_coordinate(coordinate)
    # Pull the coordinate out of rui_record. Look at the table below to find its position.
    second_coordinate = rui_record[1]
    # Compare those two values and return the result.
    if new_coordinate == second_coordinate:
        return True
    else:
        return False


def create_record(azara_record, rui_record):
    """Combine the two record types (if possible) and create a combined record group.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, coordinate, quadrant) trio.

    Returns:
        tuple or str: The combined record (if compatible), or the string "not a match" (if incompatible).
    """
    # Compare Records
    compared_records = compare_records(azara_record, rui_record)
    # Check output for true
    if compared_records:
        combine_records = azara_record + rui_record
        return combine_records
    else:
        return "not a match"


def clean_up(combined_record_group):
    """Clean up a combined record group into a multi-line string of single records.

    Parameters:
        combined_record_group (tuple): Everything from both participants.

    Returns:
        str: Everything "cleaned", excess coordinates and information are removed.

    Note:
        The return statement is a multi-lined string with items separated by newlines.
        (see HINTS.md for an example).

    """
    # 1. Start with an empty string.
    result = ""
    # 1.1 Define a tuple Containing indexes
    indexes = (0,2,3,4)
    # 2. Loop through each record.
    for record in combined_record_group:
    # 3. Extract the required items using their indexes.
        # 3.1 Use a loop to extract those elements
        new_record = tuple(record[i] for i in indexes)
    # 4. Format the items into one line using a tuple, f-string, or `str.format()`.
        # 4.1 Convert to String with New line
        record_to_string = str(new_record) + "\n"
        # Store to accumulator
        result += f"{new_record}\n"
    # 6. Return the completed string, not a list or printed output.
    return result
