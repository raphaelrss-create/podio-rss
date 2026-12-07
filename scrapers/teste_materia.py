
import requests
import trafilatura
from trafilatura.metadata import extract_metadata

URL = "https://ge.globo.com/futebol/times/fluminense/noticia/2026/12/04/contratacoes-do-fluminense-para-2027-veja-quem-chega-quem-fica-e-quem-vai-embora.ghtml"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "pt-BR,pt;q=0.9"
}

def testar_materia():
    print("Abrindo matéria do ge...")

    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=30
    )

    print("Status HTTP:", response.status_code)

    response.raise_for_status()

    metadata = extract_metadata(
        response.text,
        default_url=URL
    )

    if not metadata:
        print("Não foi possível identificar os metadados.")
        return

    print("\nRESULTADO DA EXTRAÇÃO")
    print("-" * 40)

    print("Título:", metadata.title)
    print("Autor:", metadata.author)
    print("Data:", metadata.date)
    print("Descrição:", metadata.description)
    print("URL:", URL)

    print("\nTeste concluído.")

if __name__ == "__main__":
    testar_materia()
