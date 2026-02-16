import requests
from bs4 import BeautifulSoup
from urllib.parse import quote

termos = [
    "inundações",
    "enxurradas",
    "alagamentos",
    "granizo",
    "vendavais",
    "tornado",
    "tempestades"
]

def buscar_google(termo):
    query = f"site:diariodepernambuco.com.br {termo}"
    url = f"https://www.google.com/search?q={quote(query)}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    print(f"\n🔎 Buscando por: {termo}\n")

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print("Erro na busca:", e)
        return

    soup = BeautifulSoup(response.text, "html.parser")

    resultados = soup.select("a")

    encontrados = []

    for link in resultados:
        href = link.get("href")
        titulo = link.get_text()

        if href and "/url?q=" in href:
            url_limpa = href.split("/url?q=")[1].split("&")[0]

            if "diariodepernambuco.com.br" in url_limpa:
                if len(titulo.strip()) > 20:
                    encontrados.append((titulo.strip(), url_limpa))

    if not encontrados:
        print("Nenhum resultado encontrado.")
        return

    for titulo, link in encontrados[:5]:
        print("•", titulo)
        print(" ", link)
        print()

if __name__ == "__main__":
    for termo in termos:
        buscar_google(termo)
