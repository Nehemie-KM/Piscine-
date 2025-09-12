#a = int(input())
#b = int(input())


#def multyply(a, b):
 #   return  a * b

#print(multyply(a,b))


#def compare(a, b):
 #   if a == b:
       # print("Les deux nombres sont égaux")
  #  if a < b:
       # print("Le premier nombre est plus petit que le second")
    #if a > b:
      #  print("Le premier nombre est plus grand que le second")
#print(compare(a,b))

#def counting(x):
   # for x in range(1, x + 1, 2):
        
       # print(x)
#print(counting(10))


#def ask_user():

  # while  ( i := input('Entrer un mot')) != "exit":
    #print(f'Vous avez rentrez : {i}') 
  
#ask_user()

#def safe_divide(a, b):
    #try:
      #  c =  a / b
 #   except ZeroDivisionError:
     #   c = "impossible de diviser par Zéro"
     #   print(c)
# print(safe_divide(a, b))

def display_square(size, char):
   for _ in range(size):
     print(size * char)

size = int(input("Entrez la taille du carré : "))
char = input("Entrez le caractère à utiliser : ")

display_square(size,char)