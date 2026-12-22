from pathlib import Path
import shutil
import json

pasta_base = Path(__file__).resolve().parent

nome_pasta = input("Qual o nome da pasta: ").strip()
caminho = pasta_base / nome_pasta

arquivos_movidos = []
arquivos_ignorados = []
pastas_com_erro = []
arquivos_com_erro = []
arquivos_renomeados = {}

if not caminho.is_dir():
    print("O caminho não é uma pasta válida.")
    raise SystemExit

arquivos = [item for item in caminho.iterdir() if item.is_file()]

caminho_config = pasta_base / "config.json"
with open(caminho_config, "r", encoding="utf-8") as configuration:
    config = json.load(configuration)


def porcentagem(parte, total):
    if total != 0:
        return (parte * 100) / total
    return 0


def classificar_arquivos(lista_arquivos, regras):
    resultado = {categoria: [] for categoria in regras}
    resultado["Outros"] = []

    regras_normalizadas = {}
    for categoria, extensoes in regras.items():
        if isinstance(extensoes, str):
            extensoes = [extensoes]
        regras_normalizadas[categoria] = tuple(ext.lower() for ext in extensoes)

    for arquivo_path in lista_arquivos:
        nome_lower = arquivo_path.name.lower()
        classificado = False

        for categoria, extensoes in regras_normalizadas.items():
            if extensoes and nome_lower.endswith(extensoes):
                resultado[categoria].append(arquivo_path.name)
                classificado = True
                break

        if not classificado:
            resultado["Outros"].append(arquivo_path.name)

    return resultado


def gerar_relatorio(resultado, total_arquivos):
    print("==== RELATORIO ====\n")
    for categoria, lista_de_arquivos in resultado.items():
        if len(lista_de_arquivos) > 0:
            pct = porcentagem(len(lista_de_arquivos), total_arquivos)
            print(f"{categoria} ({len(lista_de_arquivos)}) - {pct:.2f}%:")
            for arquivo in lista_de_arquivos:
                print(f"- {arquivo}")
            print("")
    print(f"total de arquivos: {total_arquivos}\n")


def renomear(objetivo):
    tentativa = 0
    novo_caminho = objetivo

    while novo_caminho.exists():
        tentativa += 1
        novo_nome = f"{objetivo.stem} ({tentativa}){objetivo.suffix}"
        novo_caminho = objetivo.parent / novo_nome

    return novo_caminho


sorting = classificar_arquivos(arquivos, config)
gerar_relatorio(sorting, len(arquivos))

confirmacao = input(
    f"você permite mover {len(arquivos)} arquivo(s)? (s - sim, n - não): "
).strip().lower()

if confirmacao == "n":
    print("confirmação negada")
    raise SystemExit
if confirmacao != "s":
    print("erro: digito não reconhecido, tente novamente")
    raise SystemExit

for categoria, lista_de_arquivos in sorting.items():
    if not lista_de_arquivos:
        continue

    pasta_nova = caminho / categoria
    try:
        pasta_nova.mkdir(parents=True, exist_ok=True)
    except OSError as erro:
        for arquivo in lista_de_arquivos:
            arquivos_com_erro.append((arquivo, "não foi possivel criar a pasta"))
        pastas_com_erro.append(f"[ERRO] não foi possivel criar pasta {categoria}: {erro}")
        continue

    for arquivo in lista_de_arquivos:
        origem = caminho / arquivo
        objetivo = pasta_nova / arquivo

        if objetivo.exists():
            sugestao = renomear(objetivo)
            pode_renomear = input(
                f"você permite renomear {arquivo} para {sugestao.name}? (s - sim, n - não): "
            ).strip().lower()

            if pode_renomear == "n":
                arquivos_ignorados.append(arquivo)
                continue
            if pode_renomear != "s":
                arquivos_ignorados.append(arquivo)
                print("erro: digito não reconhecido, arquivo ignorado por segurança")
                continue

            objetivo = sugestao

        try:
            shutil.move(str(origem), str(objetivo))
        except OSError as erro:
            arquivos_com_erro.append((arquivo, str(erro)))
            continue

        if origem.name != objetivo.name:
            arquivos_renomeados[origem.name] = objetivo.name
        arquivos_movidos.append(arquivo)

print("==== ORGANIZAÇÃO ====\n")
print(f"Arquivos movidos: {len(arquivos_movidos)}")
print(f"Arquivos renomeados: {len(arquivos_renomeados)}")
print(f"Arquivos ignorados: {len(arquivos_ignorados)}")
print(f"Arquivos com erro: {len(arquivos_com_erro)}\n")

for original, renomeado in arquivos_renomeados.items():
    print(f"[RENOMEADO] {original} → {renomeado}")
for ignorado in arquivos_ignorados:
    print(f"[IGNORADO] {ignorado} — Nome duplicado.")
for pasta_errada in pastas_com_erro:
    print(pasta_errada)
for arquivo, mensagem in arquivos_com_erro:
    print(f"[ERRO] {arquivo} — {mensagem}")
