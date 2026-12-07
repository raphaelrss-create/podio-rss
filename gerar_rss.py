
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import format_datetime

from scrapers.ge_fluminense import descobrir_noticias as noticias_fluminense
from scrapers.ge_flamengo import descobrir_noticias as noticias_flamengo
from scrapers.ge_botafogo import descobrir_noticias as noticias_botafogo
from scrapers.ge_vasco import descobrir_noticias as noticias_vasco
from scrapers.ferj import descobrir_noticias as noticias_ferj


CLUBES = [
    {
        "nome": "Fluminense",
        "arquivo": "fluminense",
        "site": "https://ge.globo.com/futebol/times/fluminense/",
        "coletor": noticias_fluminense
    },
    {
        "nome": "Flamengo",
        "arquivo": "flamengo",
        "site": "https://ge.globo.com/futebol/times/flamengo/",
        "coletor": noticias_flamengo
            },
            {
        "nome": "Botafogo",
        "arquivo": "botafogo",
        "site": "https://ge.globo.com/futebol/times/botafogo/",
        "coletor": noticias_botafogo
    },
        {
        "nome": "Vasco",
        "arquivo": "vasco",
        "site": "https://ge.globo.com/futebol/times/vasco/",
        "coletor": noticias_vasco
    },
        {
        "nome": "FERJ",
        "arquivo": "ferj",
        "site": "https://www.fferj.com.br/noticias",
        "coletor": noticias_ferj
    }
]


def gerar_feed(clube):
    nome = clube["nome"]
    print(f"\nBuscando notícias do {nome}...")

    noticias = clube["coletor"]()

    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = (
        f"ge {nome} - Pódio Carioca"
    )

    ET.SubElement(channel, "link").text = clube["site"]

    ET.SubElement(channel, "description").text = (
        f"Últimas notícias do {nome} encontradas pelo Pódio Carioca"
    )

    ET.SubElement(channel, "language").text = "pt-BR"

    ET.SubElement(channel, "lastBuildDate").text = (
        format_datetime(datetime.now(timezone.utc))
    )

    for url, titulo in noticias.items():
        item = ET.SubElement(channel, "item")

        ET.SubElement(item, "title").text = titulo
        ET.SubElement(item, "link").text = url

        ET.SubElement(
            item,
            "guid",
            isPermaLink="true"
        ).text = url

        ET.SubElement(item, "description").text = (
            "Leia a notícia original no ge: " + titulo
        )

    os.makedirs("docs/feeds", exist_ok=True)

    arquivo = f"docs/feeds/{clube['arquivo']}.xml"

    ET.ElementTree(rss).write(
        arquivo,
        encoding="utf-8",
        xml_declaration=True
    )

    print("Feed gerado:", arquivo)
    print("Total de notícias:", len(noticias))


def gerar_rss():
    for clube in CLUBES:
        try:
            gerar_feed(clube)
        except Exception as erro:
            print(f"Erro ao gerar feed do {clube['nome']}: {erro}")
            raise


if __name__ == "__main__":
    gerar_rss()
