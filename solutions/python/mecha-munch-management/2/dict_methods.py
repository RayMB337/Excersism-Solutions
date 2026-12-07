"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    # Each occurrence of an item adds 1 to its count; setdefault starts
    # new items at 0 so the increment works for both new and existing items.
    for item in items_to_add:
        current_cart[item] = current_cart.setdefault(item, 0) + 1

    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    # dict.fromkeys builds the dict in one pass: every item starts with
    # quantity 1, and duplicates in the notes collapse into a single key.
    return dict.fromkeys(notes, 1)


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    # dict.update accepts an iterable of (key, value) pairs and overwrites
    # existing recipes while adding new ones.
    ideas.update(recipe_updates)

    return ideas


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    # Sorting (key, value) tuples sorts by key first; dict() preserves
    # that insertion order.
    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    # Build {item: [quantity, aisle, refrigerated]} by unpacking the
    # aisle info after the quantity, iterating in reverse alphabetical order.
    return {
        item: [quantity, *aisle_mapping[item]]
        for item, quantity in sorted(cart.items(), reverse=True)
    }


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for item, (ordered_qty, *_) in fulfillment_cart.items():
        # Subtract the ordered amount from the current stock level.
        remaining = store_inventory[item][0] - ordered_qty

        # Anything depleted (zero or below) is reported as out of stock.
        store_inventory[item][0] = remaining if remaining > 0 else 'Out of Stock'

    return store_inventory