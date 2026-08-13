"""
Organizador Automático de Arquivos
-----------------------------------
Varre uma pasta e organiza os arquivos em subpastas de acordo
com o tipo/extensão (PDFs, Imagens, Planilhas, etc.).
Trata nomes duplicados automaticamente, sem sobrescrever nada.

Como usar:
1. Ajuste a variável PASTA_ALVO abaixo para o caminho que deseja organizar.
2. Rode: python organizador.py
3. Dica: teste primeiro numa pasta de cópia antes de usar em arquivos importantes.
"""

import os
import shutil

# ----------------------------------------------------------------
# CONFIGURAÇÃO
# ----------------------------------------------------------------

# Caminho da pasta que você quer organizar.
# No Windows fica algo como: r"C:\Users\SeuUsuario\Downloads"
# No Linux/Mac: "/home/seuusuario/Downloads"
PASTA_ALVO = r"C:\Users\User\Downloads"

# Mapeamento de extensão -> nome da subpasta de destino
CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "PDFs": [".pdf"],
    "Planilhas": [".xlsx", ".xls", ".csv"],
    "Documentos": [".doc", ".docx", ".txt", ".odt"],
    "Apresentacoes": [".ppt", ".pptx"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Audios": [".mp3", ".wav", ".flac", ".m4a"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Programas": [".exe", ".msi"],
}


def obter_categoria(extensao):
    """Retorna o nome da subpasta correspondente à extensão do arquivo."""
    extensao = extensao.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return "Outros"


def gerar_nome_sem_conflito(pasta_destino, nome_arquivo):
    """
    Se já existir um arquivo com o mesmo nome na pasta de destino,
    gera um novo nome adicionando um número: arquivo.pdf -> arquivo (1).pdf
    """
    caminho_completo = os.path.join(pasta_destino, nome_arquivo)
    if not os.path.exists(caminho_completo):
        return nome_arquivo

    nome_base, extensao = os.path.splitext(nome_arquivo)
    contador = 1
    while True:
        novo_nome = f"{nome_base} ({contador}){extensao}"
        if not os.path.exists(os.path.join(pasta_destino, novo_nome)):
            return novo_nome
        contador += 1


def organizar_pasta(pasta_alvo):
    if not os.path.isdir(pasta_alvo):
        print(f"Pasta não encontrada: {pasta_alvo}")
        return

    arquivos_movidos = 0

    for item in os.listdir(pasta_alvo):
        caminho_item = os.path.join(pasta_alvo, item)

        # Pula subpastas já existentes (só organiza arquivos soltos)
        if os.path.isdir(caminho_item):
            continue

        nome, extensao = os.path.splitext(item)
        categoria = obter_categoria(extensao)

        pasta_destino = os.path.join(pasta_alvo, categoria)
        os.makedirs(pasta_destino, exist_ok=True)

        nome_final = gerar_nome_sem_conflito(pasta_destino, item)
        destino_final = os.path.join(pasta_destino, nome_final)

        shutil.move(caminho_item, destino_final)
        print(f"Movido: {item}  ->  {categoria}/{nome_final}")
        arquivos_movidos += 1

    if arquivos_movidos == 0:
        print("Nenhum arquivo solto encontrado para organizar.")
    else:
        print(f"\nConcluído! {arquivos_movidos} arquivo(s) organizado(s).")


if __name__ == "__main__":
    organizar_pasta(PASTA_ALVO)