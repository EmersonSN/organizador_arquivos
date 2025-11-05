from pathlib import Path
import shutil

def le_pasta():
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        nome_pasta = arquivo.suffix
        print(f'Arquivo {arquivo.stem} do tipo {nome_pasta}')
        nome_pasta = nome_pasta.replace('.', '')
        
        nova_pasta = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        nova_pasta.mkdir(exist_ok=True)

def mover_arquivos():
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        if arquivo.is_dir():
            continue
        nome_pasta = arquivo.suffix
        nome_pasta = nome_pasta.replace('.', '')
        pasta_destino = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        shutil.move(arquivo, pasta_destino)

le_pasta()
mover_arquivos()