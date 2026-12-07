from pathlib import Path
import urllib.request
import zipfile

PASTA_DADOS = Path(__file__).resolve().parent / "dados"
PASTA_DADOS.mkdir(exist_ok=True)
ARQUIVO = PASTA_DADOS / "Online Retail.xlsx"
URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"

if ARQUIVO.exists():
    print(f"Base original já existe: {ARQUIVO}")
else:
    zip_path = PASTA_DADOS / "online_retail_uci.zip"
    print("Baixando a base original da UCI...")
    urllib.request.urlretrieve(URL, zip_path)
    with zipfile.ZipFile(zip_path, "r") as z:
        candidatos = [n for n in z.namelist() if n.lower().endswith(".xlsx")]
        if not candidatos:
            raise FileNotFoundError("O arquivo XLSX não foi encontrado no pacote da UCI.")
        nome = candidatos[0]
        # Extrai o arquivo original, sem transformar seu conteúdo.
        with z.open(nome) as origem, open(ARQUIVO, "wb") as destino:
            destino.write(origem.read())
    zip_path.unlink(missing_ok=True)
    print(f"Base salva sem alterações em: {ARQUIVO}")
