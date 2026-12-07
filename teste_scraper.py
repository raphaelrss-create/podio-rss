
from scrapers.ge_fluminense import descobrir_noticias

noticias = descobrir_noticias()

print("TOTAL DE NOTÍCIAS:", len(noticias))

for titulo, url in [
    (titulo, url) for url, titulo in noticias.items()
]:
    print("\n", titulo)
    print(url)
