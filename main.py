from pathlib import Path
import shutil
from datetime import datetime

def le_pasta():
    extensoes = []
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        nome_pasta = arquivo.suffix.replace('.','')
        print(f'Arquivo {arquivo.stem} do tipo {nome_pasta}')
        nome_pasta = nome_pasta.replace('.', '')
        nova_pasta = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        nova_pasta.mkdir(exist_ok=True)
        if nome_pasta not in extensoes:
            extensoes.append(nome_pasta)

    print(f'Tipos de extensões encontrados: {extensoes}')

def mover_arquivos():
    n_organizados = 0
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        if arquivo.is_dir():
            continue
        nome_pasta = arquivo.suffix.replace('.','')
        pasta_destino = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        shutil.move(arquivo, pasta_destino)
        n_organizados += 1
        loggar(arquivo.name, pasta_destino)
    print(f'Número de arquivos organizados: {n_organizados}')

def loggar(nome_arquivo, destino_arquivo):
    agora = datetime.now() 
    agora_str = agora.strftime("%d-%m-%Y %H:%M:%S")

    with(open (r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\log.txt', 'a', encoding='utf-8')) as arquivo:
        arquivo.write(f'O arquivo {nome_arquivo} está indo para a pasta {destino_arquivo} | Horário: ')
        arquivo.write(f'{agora_str}\n')


le_pasta()
mover_arquivos()