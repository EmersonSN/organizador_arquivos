from pathlib import Path

def le_pasta():
    caminho_pasta = Path(r'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador')
    for arquivo in caminho_pasta.iterdir():
        nome_pasta = arquivo.suffix
        print(f'Arquivo {arquivo.stem} do tipo {nome_pasta}')
        nome_pasta = nome_pasta.replace('.', '')
        
        nova_pasta = Path(rf'C:\Users\emerson.nascimento\Desktop\Projetos\Estudos\organizador_de_arquivos\organizador\{nome_pasta}')
        nova_pasta.mkdir(exist_ok=True)

le_pasta()