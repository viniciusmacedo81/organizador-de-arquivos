# Organizador de Arquivos em Python

Script simples para organizar arquivos de uma pasta em subpastas por extensão, usando regras configuráveis via `config.json`.

Projeto de aquecimento para praticar lógica, manipulação de arquivos (`pathlib`, `shutil`) e leitura de JSON em Python

## Como usar

1. Configure as categorias e extensões no arquivo `config.json`:
   ```json
    {
        "Imagens": [".png", ".jpg", ".jpeg"],
        "Documentos": [".pdf", ".docx", ".txt"],
        "Vídeos": [".mp4", ".mkv"],
        "Áudios": [".mp3", ".wav"],
        "Compactados": [".zip", ".rar"]
    }

2. Execute o script:

Bash:
python main.py

3. Informe o nome da pasta que deseja organizar.

4. Confira o relatório exibido no terminal e confirme se deseja mover (e, se houver duplicados, renomear) os arquivos.