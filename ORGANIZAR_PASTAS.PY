import time
from pathlib import Path

PASTA_DOWNLOADS = Path.home() / 'Downloads'
PASTA_DOCUMENTOS = Path.home() / 'Documents' 
PASTA_IMAGENS = Path.home() / 'Pictures'
PASTA_MUSICAS = Path.home() / 'Music'                   
PASTA_VIDEOS = Path.home() / 'Videos'
PASTA_OUTROS = Path.home() / 'Others'  # Pasta para outros tipos de arquivos


# Criar as pastas de destino se não existirem
for pasta in [PASTA_DOWNLOADS, PASTA_DOCUMENTOS, PASTA_IMAGENS, PASTA_MUSICAS, PASTA_VIDEOS, PASTA_OUTROS]:
    if not pasta.exists():
        pasta.mkdir(parents=True, exist_ok=True)



def organizar_pastas():
    print("verificando a pasta dowloads...")

    for arquivo in PASTA_DOWNLOADS.iterdir():
        if arquivo.is_file():
            extensao = arquivo.suffix.lower()
            if extensao in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']:
                destino = PASTA_IMAGENS / arquivo.name
            elif extensao in ['.mp3', '.wav', '.flac', '.aac']:
                destino = PASTA_MUSICAS / arquivo.name
            elif extensao in ['.mp4', '.avi', '.mkv', '.mov']:
                destino = PASTA_VIDEOS / arquivo.name
            elif extensao in ['.pdf', '.docx', '.txt', '.xlsx']:
                destino = PASTA_DOCUMENTOS / arquivo.name
            else:
                destino = PASTA_OUTROS / arquivo.name

            try:
                arquivo.rename(destino)
                print(f'Movido: {arquivo.name} para {destino}')
            except Exception as e:
                print(f'Erro ao mover {arquivo.name}: {str(e)}')


if __name__ == "__main__":
    print("Iniciando o organizador de downloads...")
    print("Pressione Ctrl+C para parar o script.")

    try:
        while True:
            organizar_pastas()
            time.sleep(10)  # Espera 10 segundos antes de verificar novamente
    except KeyboardInterrupt:
        print("Organizador de downloads parado pelo usuário. Saindo...")