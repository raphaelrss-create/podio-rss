
from scrapers.ferj import descobrir_noticias

noticias = descobrir_noticias()

print("\nTOTAL DE NOTÍCIAS:", len(noticias))

for url, titulo in noticias.items():
    print("\nTÍTULO:", titulo)
    print("LINK:", url)
    print("-" * 60)
