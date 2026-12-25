"""Set operations for categorizing dishes, drinks and ingredients."""

from sets_categories_data import (
    ALCOHOLS,
    KETO,
    OMNIVORE,
    PALEO,
    SPECIAL_INGREDIENTS,
    VEGAN,
    VEGETARIAN,
)

# Built once at import time. Order matters: the first matching category wins.
CATEGORIES = (
    ("VEGAN", VEGAN),
    ("VEGETARIAN", VEGETARIAN),
    ("PALEO", PALEO),
    ("KETO", KETO),
    ("OMNIVORE", OMNIVORE),
)


def clean_ingredients(dish_name: str, dish_ingredients: list) -> tuple[str, set]:
    """Remove duplicates from `dish_ingredients`.

    Parameters:
        dish_name (str): The name of the dish.
        dish_ingredients (list): The ingredients for the dish.

    Returns:
        tuple: Containing (dish name, ingredient set).

    This function should return a `tuple` with the name of the dish as the first item,
    followed by the de-duped `set` of ingredients as the second item.

    """
    # Clean ingredients by using set
    dish_ing = set(dish_ingredients)

    # Create cleaned dish tuple and add items
    cleaned_dish = (dish_name, dish_ing)

    # Return Cleaned Dish
    return cleaned_dish


def check_drinks(drink_name: str, drink_ingredients: list) -> str:
    """Append "Cocktail" (alcohol)  or "Mocktail" (no alcohol) to `drink_name`, based on `drink_ingredients`.

    Parameters:
        drink_name (str): Name of the drink.
        drink_ingredients (list): Ingredients in the drink.

    Returns:
        str: `drink_name` appended with "Mocktail" or "Cocktail".

    The function should return the name of the drink followed by "Mocktail" (non-alcoholic) and drink
    name followed by "Cocktail" (includes alcohol).

    """
    # Create flag: Will turn true if alcohol is present, False if not
    # Check if ingredients has alcohol
    has_alcohol = not ALCOHOLS.isdisjoint(drink_ingredients)

    # categorize drink
    return f"{drink_name} {'Cocktail' if has_alcohol else 'Mocktail'}"


def categorize_dish(dish_name: str, dish_ingredients: set) -> str:
    """Categorize `dish_name` based on `dish_ingredients`.

    Parameters:
        dish_name (str): The dish to be categorized.
        dish_ingredients (set): The ingredients for the dish.

    Returns:
        str: The dish name appended with ": <CATEGORY>".

    This function should return a string with the `dish name: <CATEGORY>` (which meal category the dish belongs to).
    `<CATEGORY>` can be any one of  (VEGAN, VEGETARIAN, PALEO, KETO, or OMNIVORE).
    All dishes will "fit" into one of the categories imported from `sets_categories_data.py`
    """
    # Clean dishes and pair them with ingredients
    _, ingredients = clean_ingredients(dish_name, dish_ingredients)

    # Iterate through available categories
    for label, category_set in CATEGORIES:
        # Check if the dish is within category and returns dish name and category
        if ingredients <= category_set:
            return f"{dish_name}: {label}"

    # The docstring guarantees a match, so fail loudly on bad data
    raise ValueError(f"No category found for {dish_name!r}")


def tag_special_ingredients(dish: tuple[str, list]) -> tuple[str, set]:
    """Compare `dish` ingredients to `SPECIAL_INGREDIENTS`.

    Parameters:
        dish (tuple): (dish name, list of dish ingredients).

    Returns:
        tuple: Containing (dish name, dish special ingredients).

    Return the dish name followed by the `set` of ingredients that require a special note on the dish description.
    For the purposes of this exercise, all allergens or special ingredients that need to be tracked are in the
    SPECIAL_INGREDIENTS constant imported from `sets_categories_data.py`.
    """
    # Step 1: Get the dish name from the first position of the tuple.
    # Step 2: Get the ingredients from the second position of the tuple.
    dish_name, dish_ingredients = dish

    # Step 3: Convert the ingredients to a set.
    #         This removes any duplicates.
    cleaned_ingredients = set(dish_ingredients)

    # Step 4: Find the ingredients that appear in BOTH your set
    #         and SPECIAL_INGREDIENTS (hint: set intersection).
    match_ingredients = cleaned_ingredients & SPECIAL_INGREDIENTS

    # Step 5: Return a tuple containing the dish name first,
    #         then the set of special ingredients from Step 6.
    # ISSUE: When returning two items or more, do not use tuple constructor
    return dish_name, match_ingredients


def compile_ingredients(dishes: list[set]) -> set:
    """Create a master list of ingredients.

    Parameters:
        dishes (list): Dish ingredient sets.

    Returns:
        set: Ingredients compiled from `dishes`.

    This function should return a `set` of all ingredients from all listed dishes.
    """
    # Step 1: Create an empty set to be your master list of ingredients.
    master_ingredients = set()
    # Step 2: Loop through each dish in the list of dishes.
    for dish in dishes:
        # Step 3: Add all of the current dish's ingredients to the
        #         master set (hint: set union or update).
        #         Sets ignore duplicates automatically.
        master_ingredients.update(dish)

    # Step 4: After the loop is finished, return the master set.
    return master_ingredients


def separate_appetizers(dishes: list, appetizers: list) -> list:
    """Determine which `dishes` are designated `appetizers` and remove them.

    Parameters:
        dishes (list): Group of dish names.
        appetizers (list): Group of appetizer names.

    Returns:
        list: Group of dish names that do not appear on appetizer list.

    The function should return the list of dish names with appetizer names removed.
    Either list could contain duplicates and may require de-duping.
    """
    # Clean Dishes
    clean_dishes = set(dishes)
    # Clean Appetizers
    # (difference() accepts any iterable, so no second set is needed here)
    # Group Names that do not appear in list
    non_appetizers = clean_dishes.difference(appetizers)
    # Convert and return list
    return list(non_appetizers)


def singleton_ingredients(dishes: list[set], intersection: set) -> set:
    """Find singleton ingredients within the group of dishes (ingredients that only appear once across dishes).

    Parameters:
        dishes (list): Group of ingredient sets.
        intersection (set): Can be one of `<CATEGORY>_INTERSECTIONS` constants imported from `sets_categories_data.py`.

    Returns:
        set: Containing singleton ingredients.

    Each dish is represented by a `set` of its ingredients.

    Each `<CATEGORY>_INTERSECTIONS` is an `intersection` of all dishes in the category. `<CATEGORY>` can be any one of:
        (VEGAN, VEGETARIAN, PALEO, KETO, or OMNIVORE).

    The function should return a `set` of ingredients that only appear in a single dish.
    """
    seen = set()  # ingredients found in at least one dish
    repeated = set()  # ingredients found in two or more dishes

    for dish in dishes:
        repeated |= seen & dish  # already seen, so it's a repeat
        seen |= dish  # record this dish's ingredients

    # Drop repeats, plus anything in the precomputed intersection
    return seen - repeated - intersection