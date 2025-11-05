from pathlib import Path
import shutil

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
    print(f'Número de arquivos organizados: {n_organizados}')

le_pasta()
mover_arquivos()