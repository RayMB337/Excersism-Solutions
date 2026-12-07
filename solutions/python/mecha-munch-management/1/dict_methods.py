"""Functions to manage a users shopping cart items."""

def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    # Create a copy of the dictionary
    shopping_cart = current_cart.copy()

    # Iterate through the items to add
    for item in items_to_add:
        shopping_cart[item] = shopping_cart.setdefault(item, 0) + 1
    return shopping_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    # Create Dictionary
    shopping_dictionary = dict.fromkeys(notes, 1)

    # Return the dictionary
    return shopping_dictionary

def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    # Update the ideas directory with the iterable
    ideas.update(recipe_updates)

    # Return updated dictionary
    return ideas

def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """
    # Access directory entries
    cart_items = cart.items()

    # Sort the items & store dictionary
    sorted_cart = dict(sorted(cart_items))

    # return cart
    return sorted_cart

def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """
    # Create a new dictionary
    fulfillment_cart = {}

    # Access `cart` items
    for item in sorted(cart.keys(), reverse=True):   # list[str], reverse order
        quantity = cart[item]                        # int
        aisle, refrigeration = aisle_mapping[item]   # str, bool
        fulfillment_cart[item] = [quantity, aisle, refrigeration]

    return fulfillment_cart


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    # Iterate through fulfillment cart
    for item in fulfillment_cart:
        # Collect sorted quantity
        quantity = fulfillment_cart[item][0]
        # Retrieve store inventory info
        store_quantity = store_inventory[item][0]
        # Calculate remaining quantity
        remaining_quantity = store_quantity - quantity
        # check if quanty is 0, "Out of Stock", Else return it
        if remaining_quantity == 0:
            store_inventory[item][0] = "Out of Stock"
        else:
            store_inventory[item][0] = remaining_quantity
    # Return store inventory
    return store_inventory
