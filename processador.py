from pathlib import Path
import shutil
from datetime import datetime

def exeggutor():
    n_organizados = 0
    extensoes = []
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        if arquivo.is_dir():
            continue
        nome_pasta = arquivo.suffix.replace('.','')
        print(f'Arquivo {arquivo.stem} do tipo {nome_pasta}')
        nome_pasta = nome_pasta.replace('.', '')
        nova_pasta = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        nova_pasta.mkdir(exist_ok=True)
        shutil.move(arquivo, nova_pasta)
        n_organizados += 1
        loggar(arquivo.name, nova_pasta)
        if nome_pasta not in extensoes:
            extensoes.append(nome_pasta)

    print(f'Número de arquivos organizados: {n_organizados}')
    print(f'Tipos de extensões encontrados: {extensoes}')

def loggar(nome_arquivo, destino_arquivo):
    with(open (r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\log.log', 'a', encoding='utf-8')) as arquivo:
        agora = datetime.now() 
        agora_str = agora.strftime("%d-%m-%Y %H:%M:%S")
        arquivo.write(f'{agora_str} - O arquivo {nome_arquivo} está indo para a pasta {destino_arquivo}\n')