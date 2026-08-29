import os
from datetime import datetime

pasta_resultado = "resultados"

def aviso_etico():
    print()
    print("*"*60)
    print("AVISO: ferramentas de uso EXCLUSIVO em laboratorio")
    print("controlado e com autorizacao. uso endevido e crime")
    print("art. 154-A do codigo penal")
    print("*"*60)

def banner(titulo):
    print()
    print("-"*50)
    print(f"  {titulo}" )
    print("-"* 50 ) 

def timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S") 

def ler_linhas_arquivos(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return[linha.strip() for linha in arquivo]

def garantir_pasta(caminho):
    if not os.path.exists(caminho):
        os.mkdir(caminho) 

def salvar_resultados(nome_ferramenta, conteudo):
    garantir_pasta(pasta_resultado)
    nome_arquivo = f"{nome_ferramenta}_{timestamp()}.txt"
    caminho = os.path.join(pasta_resultado, nome_arquivo) 
    with open(caminho, 'w', encoding='utf-8') as arquivo:
        arquivo.write(conteudo)

    print(f"Resultado salvo em: {caminho}")
    return caminho