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
        teleport(new_x_coordinate, new_y_coordinate): Move Alien object to
            new coordinates.
        collision_detection(other): Implementation TBD.

    """

    # Shared by all instances: counts every Alien ever created.
    total_aliens_created = 0

    def __init__(self, x_coordinate, y_coordinate):
        """Place a new Alien at the given coordinates with full health."""
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3
        # Update through the class so the counter stays shared.
        Alien.total_aliens_created += 1

    def hit(self):
        """Remove one health point, never dropping below zero."""
        if self.health > 0:
            self.health -= 1

    def is_alive(self):
        """Return True if the Alien has any health left."""
        return self.health > 0

    def teleport(self, new_x_coordinate, new_y_coordinate):
        """Move the Alien to new coordinates."""
        self.x_coordinate = new_x_coordinate
        self.y_coordinate = new_y_coordinate

    def collision_detection(self, other):
        """Detect a collision with another object (not yet implemented)."""


# TODO (Student): Create the new_aliens_collection() function below to call your
# Alien class with a list of coordinates
def new_aliens_collection(positions):
    """Return a list of Aliens, one for each (x, y) pair in positions."""
    # Each tuple is unpacked directly into the two constructor arguments.
    return [Alien(x, y) for x, y in positions]