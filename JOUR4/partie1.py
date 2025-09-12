from pymongo import MongoClient

client = MongoClient("localhost",27017)
db = client["Nobel"]
laureates = db["laureates"]
prizes = db["prizes"]

def  get_mongo_client(host ="localhost",port =27017):
    client = MongoClient(host,port)
    return client 
get_mongo_client()

def get_all_laureates(host = "localhost", port = 27017):
    client = MongoClient(host,port)
    db = client["Nobel"]
    laureates = db["laureates"]
    laureateslist = list(laureates.find({}))
    return laureateslist
get_all_laureates()

def get_laureates_information(host = "localhost", port = 27017):
    client = MongoClient(host,port)
    db = client["Nobel"]
    laureates = db["laureates"]
    laureateslist = list(laureates.find({},{"firstname": True, "surname":True,"born":True}))
    return laureateslist
get_laureates_information()

def get_prizes_categorie(host = "localhost", port = 27017):
    client = MongoClient(host,port)
    db = client["Nobel"]
    prizes = db["prizes"]
    prizescategories = list(prizes.find({}, {"category": True}))
    return prizescategories
get_prizes_categorie()

def get_category_laureates(category,host = "localhost", port = 27017):
    client = MongoClient(host,port)
    db = client["Nobel"]
    laureates = db["laureates"]
    laureateslist = list(laureates.find({"prizes.category": category},{"firstname": True, "surname":True,"born":True}))
    return laureateslist
get_prizes_categorie()

def get_country_laureates(contry, host = "localhost", port = 27017):
    client = MongoClient(host,port)
    db = client["Nobel"]
    laureates = db["laureates"]
    laureateslist = list(laureates.find({"bornCountry.country": contry},{"firstname": True, "surname":True,"bornCountry":True}))
    return laureateslist




def get_shared_prizes(host="localhost", port=27017):
    client = MongoClient(host, port)
    db = client["Nobel"]
    laureates = db["laureates"]

    laureateslist = list(laureates.find({}, {"_id": False, "firstname": True, "surname": True, "prizes": True}))

    prize_counter = {}
    for laureate in laureateslist:
        firstname = laureate.get("firstname", "")
        surname = laureate.get("surname", "")
        prizes = laureate.get("prizes", [])
        for prize in prizes:
            year = prize.get("year")
            category = prize.get("category")
            if year is None or category is None:
                continue

            key = (year, category)
            if key not in prize_counter:
                prize_counter[key] = []
            prize_counter[key].append({"firstname": firstname, "surname": surname})

           
    shared_prizes = []
    for (year, category), laureates_list in prize_counter.items():
        if len(laureates_list) >= 2:
            shared_prizes.append({"year": year,"category": category,"laureates": laureates_list })

    return shared_prizes
