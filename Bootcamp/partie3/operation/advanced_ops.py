


def multyply(a, b):
     return  a * b



def safe_divide(a, b):
    try:
       c =  a / b
    except ZeroDivisionError:
      c = "impossible de diviser par Zéro"
