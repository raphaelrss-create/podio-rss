
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

SITE = "https://www.fferj.com.br/noticias"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Accept-Language": "pt-BR,pt;q=0.9"
}


def descobrir_noticias():
    print("Acessando notícias da FERJ...")

    response = requests.get(
        SITE,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    noticias = {}

    for link in soup.select("a[href]"):
        url = urljoin(SITE, link["href"])
        dominio = urlparse(url).hostname
        caminho = urlparse(url).path
        titulo = link.get_text(" ", strip=True)

        if (
            dominio in ("www.fferj.com.br", "fferj.com.br")
            and caminho.startswith("/noticias/")
            and len(caminho) > len("/noticias/")
            and len(titulo) > 12
        ):
            noticias[url] = titulo

    return noticias


if __name__ == "__main__":
    try:
        noticias = descobrir_noticias()

        print("\nTOTAL DE NOTÍCIAS:", len(noticias))

        for url, titulo in noticias.items():
            print("\nTÍTULO:", titulo)
            print("LINK:", url)
            print("-" * 60)

    except Exception as erro:
        print("Erro na coleta:", erro)
        raise
