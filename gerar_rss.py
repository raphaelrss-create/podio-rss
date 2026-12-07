
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import format_datetime

from scrapers.ge_fluminense import descobrir_noticias

def gerar_rss():
    print("Buscando notícias do ge Fluminense...")

    noticias = descobrir_noticias()

    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = (
        "ge Fluminense - Pódio Carioca"
    )

    ET.SubElement(channel, "link").text = (
        "https://ge.globo.com/futebol/times/fluminense/"
    )

    ET.SubElement(channel, "description").text = (
        "Últimas notícias do Fluminense encontradas pelo Pódio Carioca"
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

    arquivo = "docs/feeds/fluminense.xml"

    ET.ElementTree(rss).write(
        arquivo,
        encoding="utf-8",
        xml_declaration=True
    )

    print("Feed gerado:", arquivo)
    print("Total de notícias:", len(noticias))


if __name__ == "__main__":
    gerar_rss()
