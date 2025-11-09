# Organizador Automático de Downloads

Este é um script Python que organiza automaticamente os arquivos da pasta Downloads do Windows, movendo-os para as pastas apropriadas com base em suas extensões.

## Funcionalidades

- Monitora a pasta Downloads continuamente
- Organiza arquivos por tipo:
  - Imagens (.jpg, .jpeg, .png, .gif, .bmp, .tiff) → Pasta Pictures
  - Músicas (.mp3, .wav, .flac, .aac) → Pasta Music
  - Vídeos (.mp4, .avi, .mkv, .mov) → Pasta Videos
  - Documentos (.pdf, .docx, .txt, .xlsx) → Pasta Documents
  - Outros tipos → Pasta Others

## Como usar

1. Clone o repositório
2. Execute o script Python:
```bash
python ORGANIZAR_PASTAS.PY
```
3. O script começará a monitorar a pasta Downloads
4. Para parar o script, pressione Ctrl+C

## Requisitos

- Python 3.x
- Sistema Operacional Windows

## Bibliotecas utilizadas

- `pathlib`: Para manipulação de caminhos de arquivos
- `time`: Para controle de intervalo entre verificações