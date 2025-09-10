from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE

class BurgerTestData:
    """Тестовые данные для класса Burger."""

    PRICE_COMBINATIONS = [
        (100, [50, 50], 300),
        (200, [], 400),
        (150, [100], 400),
        (300, [200, 100], 900),
    ]

    RECEIPT_COMBINATIONS = [
        (
            "black bun", 100,
            [(INGREDIENT_TYPE_FILLING, "cutlet", 100)],
            "(==== black bun ====)\n= filling cutlet =\n(==== black bun ====)\n\nPrice: 300"
        ),
        (
            "white bun", 200,
            [(INGREDIENT_TYPE_SAUCE, "sour cream", 200)],
            "(==== white bun ====)\n= sauce sour cream =\n(==== white bun ====)\n\nPrice: 600"
        ),
        (
            "red bun", 300,
            [ (INGREDIENT_TYPE_FILLING, "sausage", 300), (INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
            ],
            "(==== red bun ====)\n= filling sausage =\n= sauce hot sauce =\n(==== red bun ====)\n\nPrice: 1000"
        ),
    ]
