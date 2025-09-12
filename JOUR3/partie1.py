import requests
#url = "https://restcountries.com/v3.1/name/france"
code  = ["fr","us"] 
info = ["capital","languages"]

def get_request(url):
    a = requests.get(url)
    stat = a.status_code
    data = a.json()
    return(stat,data)
#result = get_request(url)
#print(result)



def get_conntries_ifno(code, info):

    code_join = ",".join(code)
    info_join = ",".join(info)
    url2 = f"https://restcountries.com/v3.1/alpha?codes={code_join}&fields={info_join}"
    b = requests.get(url2)
    statu = b.status_code
    datas = b.json()
    return (statu,datas)

print(get_conntries_ifno(code,info))