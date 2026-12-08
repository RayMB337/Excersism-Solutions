"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    # *args collects every positional argument into a tuple,
    # so converting it to a list gives the wagon numbers in the order passed.
    return list(args)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    # Unpack the list: the first two wagons are misplaced,
    # the third is the locomotive, and the rest are the remaining wagons.
    first, second, locomotive, *rest = each_wagons_id

    # Rebuild the train in the correct order:
    # 1. the locomotive goes first,
    # 2. then the missing wagons are inserted right after it,
    # 3. then the remaining wagons,
    # 4. and finally the two misplaced wagons go to the end.
    return [locomotive, *missing_wagons, *rest, first, second]


def add_missing_stops(route, **stops):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    # **stops collects keyword arguments (e.g. stop_1="Berlin") into a dict.
    # Dicts preserve insertion order, so .values() keeps the stops in the
    # order they were given. Return a new dict with a "stops" key added,
    # leaving the original route untouched.
    return {**route, "stops": list(stops.values())}


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    # Merge both dicts into a new one. On duplicate keys,
    # the values from more_route_information take precedence.
    return {**route, **more_route_information}


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    # The depot rows and columns are swapped, so transpose the structure.
    # zip(*wagons_rows) pairs up the i-th item of every row (as tuples);
    # each group is converted back to a list to keep the list-of-lists shape.
    return [list(column) for column in zip(*wagons_rows)]
