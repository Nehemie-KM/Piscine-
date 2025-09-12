# partie1.py
import requests

def get_companies_with_name(name: str) -> list[dict]:
    url = "https://entreprise.data.gouv.fr/api/sirene/v3/unites_legales"
    params = {"q": name, "per_page": 10}

    try:
        r = requests.get(url, params=params, timeout=5)
        if r.status_code != 200:
            print("Erreur HTTP:", r.status_code)
            return []

        data = r.json()
        print("Clés disponibles dans la réponse :", data.keys())  # Debug
        if not data:
            print("Réponse vide de l'API")
            return []

        companies = data.get("unites_legales") or data.get("results") or []
        if not companies:
            print("Aucune entreprise trouvée. Voici la réponse brute :")
            print(data)  # Debug complet
            return []

        results = [
            {
                "siren": c.get("siren"),
                "name": c.get("denomination") or c.get("nom_complet"),
                "creation_date": c.get("date_creation")
            }
            for c in companies[:10]
        ]
        return results

    except Exception as e:
        print("Erreur attrapée:", e)
        return []


if __name__ == "__main__":
    print(get_companies_with_name("Renault"))
