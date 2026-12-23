import operator

# Division questions are always built to divide evenly, so // is exact
_operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.floordiv,
}


def calculate(a: int, operation: str, b: int) -> int:
    return _operations[operation](a, b)


operator_to_english = {
    "+": "adding",
    "-": "subtracting",
    "*": "multiplying",
    "/": "dividing",
}
english_to_operator = {
    "add": "+",
    "subtract": "-",
    "multiply": "*",
    "divide": "/",
}
