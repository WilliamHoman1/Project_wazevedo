import inspect


def classify_triangle(a, b, c):
    """Classifies a triangle based on the length of its sides.

    Classifies a triangle as one of the following based on the
    length of its sides a, b, and c:

    - Equilateral
    - Isosceles
    - Scalene
    - Invalid

    Returns a string with the classification result.
    """
    # Placeholder - Write code here!
    return None  # Placeholder


def display_triangle_information(a, b, c):
    """Displays the classification of a triangle

    Given a triangle with sides a, b, and c,
    displays what the sides are and what kind of
    triangle it is.
    """
    print(inspect.cleandoc(f"""
    A triangle with sides:
    a: {a}
    b: {b}
    c: {c}
    is {classify_triangle(a, b, c)}.
    """))


if __name__ == "__main__":
    display_triangle_information(2, 2, 2) # Should be Equilateral
    display_triangle_information(5, 5, 7) # Should be Isosceles
    display_triangle_information(2, 3, 4) # Should be Scalene
    display_triangle_information(-10, -10, -10) # Should be Invalid
    display_triangle_information(5, 1, 100) # Should be Invalid