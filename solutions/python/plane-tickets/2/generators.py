"""Functions to automate Conda airlines ticketing system."""

SEAT_LETTERS = "ABCD"
SKIPPED_ROW = 13
TICKET_CODE_LENGTH = 12


def generate_seat_letters(number: int):
    """Generate a series of letters for airline seats.

    Parameters:
        number (int): Total number of seat letters to be generated.

    Returns:
        generator: A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D the sequence starts again with A.
        For example: A, B, C, D, A, B

    """
    for index in range(number):
        # The remainder wraps the index back to "A" after "D".
        yield SEAT_LETTERS[index % len(SEAT_LETTERS)]


def generate_seats(number: int):
    """Generate a series of identifiers for airline seats.

    Parameters:
        number (int): The total number of seats to be generated.

    Returns:
        generator: A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """
    for index, letter in enumerate(generate_seat_letters(number)):
        row = index // len(SEAT_LETTERS) + 1
        # Shift row 13 and everything after it up by one.
        if row >= SKIPPED_ROW:
            row += 1
        yield f"{row}{letter}"


def assign_seats(passengers: list[str]) -> dict[str, str]:
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """
    # zip() pairs each name with the next seat, in order.
    return dict(zip(passengers, generate_seats(len(passengers))))


def generate_codes(seat_numbers: list[str], flight_id: str):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """
    for seat_number in seat_numbers:
        # Pad on the right with zeros up to the required length.
        yield f"{seat_number}{flight_id}".ljust(TICKET_CODE_LENGTH, "0")