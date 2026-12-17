
import math

def needs_multiplication(previous,current,functions,constants):

    if previous in functions and current == "(":
        return False
    
    can_end = (isinstance(previous,float) or previous == ")" or previous in constants)

    can_start = (isinstance(current,float) or current == "(" or current in functions or current in constants)

    return can_end and can_start


def tokenize(expression):

    tokens = []
    previous_token = None
    i = 0

    functions = {
    "sin", "cos", "tan",
    "asin", "acos", "atan",
    "sinh", "cosh", "tanh",
    "sqrt", "cbrt", "yroot",
    "log", "ln"
}

    constants = {"pi", "e"}

    while i < len(expression):

        char = expression[i]

        # Ignore spaces
        if char.isspace():
            i += 1
            continue

        # Read numbers (including decimals)
        if char.isdigit() or char == ".":

            number = ""

            while i < len(expression) and (expression[i].isdigit() or expression[i] == "."):

                if expression[i] == "." and "." in number:
                    raise ValueError("Invalid decimal number")

                number += expression[i]
                i += 1

            number = float(number)

            if tokens and needs_multiplication(previous_token, number, functions, constants):
                tokens.append("*")

            tokens.append(number)
            previous_token = number
            continue

        # Read function names and constants
        elif char.isalpha():

            name = ""

            while i < len(expression) and expression[i].isalpha():
                name += expression[i]
                i += 1

            if tokens and needs_multiplication(previous_token, name, functions, constants):
                tokens.append("*")

            tokens.append(name)
            previous_token = name
            continue


        # Handle operators and parentheses
        elif char in "+-*/%^(),!":

            if char == "-" and (previous_token is None or previous_token in ("+", "-", "*", "/", "%", "^", "(", "~")):
                tokens.append("~")
                previous_token = "~"

            else:

                if tokens and needs_multiplication(previous_token, char, functions, constants):
                    tokens.append("*")

                tokens.append(char)
                previous_token = char
            i += 1
            continue

        else:
            raise ValueError("Invalid character")

    return tokens




class Parser:

    def __init__(self,token):
        self.token = token
        self.position = 0

        self.functions ={
        # Trignimetric
        "sin":lambda x:math.sin(math.radians(x)),
        "cos":lambda x:math.cos(math.radians(x)),
        "tan":lambda x:math.tan(math.radians(x)),

        # Inverse Trignometric
        "asin":lambda x:math.degrees(math.asin(x)),
        "acos":lambda x:math.degrees(math.acos(x)),
        "atan":lambda x:math.degrees(math.atan(x)),

        # Hyperbolic
        "sinh":math.sinh,
        "cosh":math.cosh,
        "tanh":math.tanh,

        # powers
        "x^y":lambda x,y:math.pow(x,y),

        # Roots
        "sqrt":math.sqrt,
        "cbrt":lambda x:math.copysign(abs(x)**(1/3),x),
        "yroot":lambda x,y:(math.copysign(abs(x)**(1/y),x) if x<0 and y%2!=0 else x**(1/y)),

        # Logarithmic
        "log":math.log10,
        "ln":math.log,
                    }

        self.constants ={
            "pi":math.pi,
            "e":math.e
                        }


    def current_token(self):

        if self.position < len(self.token):
            return self.token[self.position]

        return None


    def consume(self):
        token = self.current_token()
        self.position += 1

        return token


    def parse_expression(self):

        result = self.parse_term()

        while self.current_token() in ("+","-"):

            operator = self.consume()
            right = self.parse_term()

            if operator == "+":
                result += right
            else:
                result -= right

        return result


    def parse_term(self):

        result = self.parse_power()

        while self.current_token() in ("*","/","%"):
            operator = self.consume()
            right = self.parse_power()

            if operator == "*":
                result *= right
            elif operator == "/":
                result /= right
            elif operator == "%":
                result %= right

        return result


    def parse_power(self):

        result = self.parse_factorial()

        if self.current_token() == "^":

            self.consume()

            right = self.parse_power()

            result = result ** right

        return result


    def parse_unary(self):

        if self.current_token() == "~":

            self.consume()

            return -self.parse_power()
        elif self.current_token() == "+":

            self.consume()

            return self.parse_unary()
        
        return self.parse_power()


    def parse_factorial(self):

        result = self.parse_primary()

        while self.current_token() == "!":

            self.consume()

            if result < 0 or not float(result).is_integer():
                raise ValueError("Invalid factorial")

            result = math.factorial(int(result))

        return result


    def parse_primary(self):

        token = self.current_token()

        if isinstance(token ,float):

            self.consume()

            return token
        
        elif token == "(":

            self.consume()

            result = self.parse_expression()

            if self.current_token() != ")":
                raise ValueError("Mismatched parenthesis")

            self.consume()

            return result

        elif isinstance(token, str) and token in self.functions: 

            function = self.functions[token]

            self.consume()

            if self.current_token() != "(":
                raise ValueError("expected  '(' after function ")

            self.consume()

            argument = []

            argument.append(self.parse_expression())

            while self.current_token() == ",":
                self.consume()
                argument.append(self.parse_expression())

            if self.current_token() ==")":

                self.consume()

                return function(*argument)
            
            else:
                raise ValueError("Mismatched parenthesis")

        elif isinstance(token,str) and token in self.constants:

            self.consume()

            return self.constants[token]
        
        print("Invalid token:", repr(token))
        print("Token type:", type(token))
        raise ValueError("Invalid expression")


def calculate(expression):

    tokens = tokenize(expression)

    parser = Parser(tokens)

    result = parser.parse_expression()

    if parser.current_token() is not None:
        raise ValueError("Invalid expression")

    return result

def format_result(result):

    if isinstance(result, float) and result.is_integer():
        return str(int(result))

    return str(result)

