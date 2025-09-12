from operation.basic_ops import add,substract
from operation.advanced_ops import multyply, safe_divide

def do_op(a,b,operator):
    if operator == "+":
        return add(a,b)
    elif operator == "-":
        return substract(a,b)
    elif operator == "*":
        return multyply(a,b)
    elif operator == "/":
        return safe_divide(a,b)
    else:
        return None
    
a = int(input())
b = int(input())
operator = input()

print(do_op(a,b,operator))

