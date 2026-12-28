"""Functions to automate Conda airlines ticketing system."""


def generate_seat_letters(number):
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
    # Establish a Seat Letter Sequence
    letter_sequence = ["A", "B", "C", "D"]
    # Track Current Position with counter
    starting_counter = 0

    # Create a loop (non-Infinite)
    while number > 0:
        # Retrieve letter currently in counter
        letter_at_counter = letter_sequence[starting_counter]
        # Yield that letter
        yield letter_at_counter
        # Increase the counter
        starting_counter += 1
        # If counter reaches number, reset
        if starting_counter == number:
            starting_counter = 0


def generate_seats(number):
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

    # Define the four available seat letters.
    seat_letters = ["A", "B", "C", "D"]

    # Start generating seats from row 1.
    row = 1

    # Keep track of how many seats have been generated.
    seats_generated = 0

    # Continue until the requested number of seats is reached.
    while seats_generated < number:

        # Skip row 13 because it does not exist.
        if row == 13:
            row += 1
            continue

        # Generate each of the four seats in the current row.
        for letter in seat_letters:

            # Stop if the requested number of seats has been reached.
            if seats_generated >= number:
                break

            # Yield the current row and seat letter as a string.
            yield f"{row}{letter}"

            # Increment the number of generated seats.
            seats_generated += 1

        # Move to the next row.
        row += 1


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    # Create an empty dictionary to store passenger-seat assignments.
    assignments = {}

    # Generate enough seats for all passengers.
    seats = generate_seats(len(passengers))

    # Pair each passenger with their corresponding seat.
    for passenger, seat in zip(passengers, seats):

        # Store the passenger as the key and their seat as the value.
        assignments[passenger] = seat

    # Return the completed passenger-seat dictionary.
    return assignments


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    # Iterate through every assigned seat number.
    for seat in seat_numbers:

        # Combine the flight identifier and seat number.
        ticket_code = f"{flight_id}{seat}"

        # Yield the ticket code.
        yield ticket_code
