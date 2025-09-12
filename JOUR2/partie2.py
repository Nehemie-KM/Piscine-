def read_all_lines():  # exo 2.1
    liste = []
    with open("data.csv", "r",) as la:
        all_line = la.readlines()

    onetwo = all_line[1:]  
    for idx, line in enumerate(onetwo,):  
        values = line.strip().split(";")
        liste.append((idx, *values))  

    print(liste)
    return liste

read_all_lines()
