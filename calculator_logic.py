#  LOGIC PROGRAM FOR CALCULATOR

def tokenize(expression):
    tokens = []
    number = ""
    previous_token = None

    for char in expression:

        if char.isspace():
            continue

        if char.isdigit():
            number += char

        elif char == ".":
            if "." in number:
                raise ValueError("Invalid decimal number")
            number += char

        else:
            if number:
                tokens.append(float(number))
                previous_token = tokens[-1]
                number = ""

            if char == "-" and (previous_token is None or (isinstance(previous_token, str)and previous_token in "+-*/%(")):
                tokens.append("~")
                previous_token  = "~"

            elif char in "+-*/%()":
                tokens.append(char)
                previous_token = char

    if number:
        tokens.append(float(number))

    return tokens



def insert_multiplication(tokens):

    new_tokens = []

    for i, token in enumerate(tokens):

        new_tokens.append(token)

        if i == len(tokens) - 1:
            continue

        next_token = tokens[i + 1]

        if (
            isinstance(token, (int, float))
            and next_token == "("
        ) or (
            token == ")"
            and isinstance(next_token, (int, float))
        ) or (
            token == ")"
            and next_token == "("
        ):

            new_tokens.append("*")

    return new_tokens



def precedence(op):

    if op == ("~"):
        return 3
    if op in ("+","-"):
        return 1
    if op in ("/","*","%"):
        return 2
    return 0

def apply_unary_operator(a,operator):
    if operator == "~":
        return -a

def apply_operator(a,b,op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    elif op == "%":
        return a % b
    else:
        raise ValueError("Invalid operator")



def validate_tokens(tokens):

    if not tokens:
        raise ValueError("Empty expression")

    expecting_number = True
    bracket_count = 0

    for token in tokens:

        if isinstance(token, (int, float)):

            if not expecting_number:
                raise ValueError("Missing operator")

            expecting_number = False

        elif token == "(":

            if not expecting_number:
                raise ValueError("Missing operator before (")

            bracket_count += 1
            expecting_number = True

        elif token == ")":

            if expecting_number:
                raise ValueError("Invalid expression near )")

            bracket_count -= 1

            if bracket_count < 0:
                raise ValueError("Mismatched parentheses")

            expecting_number = False

        elif token == "~":

            if not expecting_number:
                raise ValueError("Unexpected unary minus")

            expecting_number = True

        elif token in ("+", "-", "*", "/", "%"):

            if expecting_number:
                raise ValueError("Unexpected operator")

            expecting_number = True

    if bracket_count != 0:
        raise ValueError("Mismatched parentheses")

    if expecting_number:
        raise ValueError("Expression cannot end with an operator")



def evaluate_tokens(tokens):

    tokens = insert_multiplication(tokens)

    validate_tokens(tokens)

    numbers = []
    operators = []

    def calculate_top():
        operator = operators.pop()

        if operator == "~":
            if not numbers:
                raise ValueError("Missing Operand")
            a = numbers.pop()
            numbers.append(apply_unary_operator(a, operator))

        else:
            if len(numbers) < 2 :
                raise ValueError("Missing operand")
            
            b = numbers.pop()
            a = numbers.pop()
            numbers.append(apply_operator(a, b, operator))

    for token in tokens:

        if isinstance(token, (int, float)):
            numbers.append(token)

        elif token == "(":
            operators.append(token)

        elif token == ")":

            while operators and operators[-1] != "(":
                calculate_top()

            if not operators:
                raise ValueError("Mismatched parentheses")

            operators.pop()

            while operators and operators[-1] == "~":
                calculate_top()

        elif token == "~":
            operators.append(token)

        else:
            while (operators and operators[-1] != "("and precedence(operators[-1]) >= precedence(token)):

                calculate_top()

            operators.append(token)

    while operators:
        if operators[-1] == "(":
            raise ValueError("Mismatched parentheses")

        calculate_top()

    if len(numbers) != 1:
        raise ValueError("Invalid expression")

    return numbers[0]


def calculate(expression):

    tokens = tokenize(expression)
    tokens = insert_multiplication(tokens)

    validate_tokens(tokens)

    answer = evaluate_tokens(tokens)

    return answer

def format_result(result):

    if result == int(result):
        return str(int(result))

    return str(result)



