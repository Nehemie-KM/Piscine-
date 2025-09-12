file = open("filename.txt","r")
b = file.read()

def read_one():#exo 1 
    print(b)

read_one()

def write_text(): #exo 2 
    file = open("nexdoc.txt", "w")
    file.write("Bien le bonjour population")
    file.close()
    
write_text()

def copy_characters(nb): # exo 3 
    
    file = open("nexdoc.txt","r")
    c = file.read()[:nb]
    file.close()
    new_file = open("newdoc.txt","w")
    new_file.write(c)
    file.close
copy_characters(12)

def read_all_lines(): #exo 4
    file = open("nexdocom.txt","r")
    all_line = file.readlines()
    onetwo = all_line[::2]
    file.close()
    print(all_line) 
    print(onetwo)

read_all_lines()

def write_text_better(): #exo 5.1
    with open("nexdoc.txt","a") as la:
        la.write("test, nouveau texte exo 5")
        contenu = "test, nouveau texte exo 5\n"
        la.write(contenu)
        

write_text_better()

def copy_characters_better(nb): # exo 3 
    
    with open("nexdoc.txt","r") as la, open("newdoc.txt","w") as le:
     c = la.read()[:nb]
    le.write(c)
copy_characters_better(12)