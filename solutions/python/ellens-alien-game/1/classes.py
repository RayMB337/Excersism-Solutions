"""Solution to Ellen's Alien Game exercise."""


class Alien:
    """Create an Alien object with location x_coordinate and y_coordinate.

    Attributes:
        (class) total_aliens_created (int): Total number of Alien instances.
        x_coordinate (int): Position on the x-axis.
        y_coordinate (int): Position on the y-axis.
        health (int): Number of health points.

    Methods:
        hit(): Decrement Alien health by one point.
        is_alive(): Return a boolean for if Alien is alive (if health is > 0).
        teleport(new_x_coordinate, new_y_coordinate): Move Alien object to new coordinates.
        collision_detection(other): Implementation TBD.

    """

    # Default Variable - Number of Health points
    health = 3
    # Default Variable - Shared Counter
    total_aliens_created = 0

    # Initialize Instance Variables
    def __init__(self, x, y):
        self.x_coordinate = x
        self.y_coordinate = y
        Alien.total_aliens_created += 1

    # Hit Method: Removes Health by one point
    def hit(self):
        if self.health == 0:
            pass
        else:
            self.health = self.health - 1

    # is_alive(): Returns boolean if the character is alive or not
    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False

    # Teleport: Move alien object to new coordinates
    def teleport(self, new_x_coordinate, new_y_coordinate):
        # Access coordinate values and update with new
        self.x_coordinate = new_x_coordinate
        self.y_coordinate = new_y_coordinate

    # Collision_Detection: Implementation TBD
    def collision_detection(self, other):
        pass


# TODO (Student): Create the new_aliens_collection() function below to call your Alien class with a list of coordinates
def new_aliens_collection(positions):
    # Create an Empty list
    collection_alien_objects = []

    # Loop Through positions
    for position in positions:
        # Unpack Coordinates
        x, y = position
        # Create new alien object from unpacked positions
        new_alien = Alien(x, y)
        # Store unpacked positions to list
        collection_alien_objects.append(new_alien)
    return collection_alien_objects
