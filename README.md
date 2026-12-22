# Organizador de Arquivos em Python

Script simples para organizar arquivos de uma pasta em subpastas por extensão, usando regras configuráveis via `config.json`.

Projeto de aquecimento para praticar lógica, manipulação de arquivos (`pathlib`, `shutil`) e leitura de JSON em Python

## Como usar

1. Configure as categorias e extensões no arquivo `config.json`:
   ```json
   {
     "Imagens": [".jpg", ".jpeg", ".png", ".webp"],
     "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
     "Compactados": [".zip", ".rar"]
   }