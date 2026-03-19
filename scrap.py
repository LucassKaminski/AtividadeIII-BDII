from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

url = "https://diasimobiliaria.com.br/busca"
driver.get(url)

time.sleep(5)

imoveis = driver.find_elements(By.CLASS_NAME, "property-card")

dados = []

for imovel in imoveis:
    try:
        titulo = imovel.find_element(By.CLASS_NAME, "property-title").text
    except:
        titulo = None

    try:
        preco = imovel.find_element(By.CLASS_NAME, "property-price").text
    except:
        preco = None

    try:
        endereco = imovel.find_element(By.CLASS_NAME, "property-address").text
    except:
        endereco = None

    try:
        detalhes = imovel.find_elements(By.CLASS_NAME, "property-detail")
        quartos = detalhes[0].text if len(detalhes) > 0 else None
        banheiros = detalhes[1].text if len(detalhes) > 1 else None
        vagas = detalhes[2].text if len(detalhes) > 2 else None
    except:
        quartos = banheiros = vagas = None

    dados.append({
        "titulo": titulo,
        "preco": preco,
        "endereco": endereco,
        "quartos": quartos,
        "banheiros": banheiros,
        "vagas": vagas
    })


for d in dados:
    print(d)

driver.quit()