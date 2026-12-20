import csv
import matplotlib.pyplot as plt
ficheiro = r"C:\Users\anava\Downloads\archive\nanotox_dataset.csv"
def escolher_valor(dados, coluna, pergunta):
valores = sorted(set(linha[coluna] for linha in dados))
if coluna == "Expotime":
valores.sort(key=float)
print("\n" + pergunta)
for numero, valor in enumerate(valores, start=1):
print(f"{numero} - {valor}")
while True:
escolha = input("Escolhe o número: ")
if escolha.isdigit() and 1 <= int(escolha) <= len(valores):
return valores[int(escolha) - 1]
print("Opção inválida. Tenta novamente.")
def filtrar_dados(dados):
np_escolhida = escolher_valor(dados, "NPs", "Escolhe o tipo de nanopartícula:")
tempo_escolhido = escolher_valor(dados, "Expotime", "Escolhe o tempo de
exposição:")
filtrados = []
for linha in dados:
if linha["NPs"] == np_escolhida and linha["Expotime"] == tempo_escolhido:
filtrados.append(linha)
return filtrados, np_escolhida, tempo_escolhido
def select_sample(dados):
filtrados, np_escolhida, tempo = filtrar_dados(dados)
if len(filtrados) == 0:
print("Não foram encontrados dados para essa escolha.")
return
print(f"\nAmostras de {np_escolhida}, com tempo de exposição {tempo}:")
print("NPs | Expotime | dosage | class")
for linha in filtrados[:10]:
print(linha["NPs"], "|", linha["Expotime"], "|", linha["dosage"], "|", linha["class"])
def preparar_contagens(filtrados):
doses = sorted(set(float(linha["dosage"]) for linha in filtrados))
classificações = sorted(set(linha["class"] for linha in filtrados))
contagens = {}
for dose in doses:
contagens[dose] = {}
for classificação in classificações:
contagens[dose][classificação] = 0
for linha in filtrados:
if float(linha["dosage"]) == dose:
classificação = linha["class"]
contagens[dose][classificação] += 1
return doses, classificações, contagens
def line_graphics(dados):
filtrados, np_escolhida, tempo = filtrar_dados(dados)
if len(filtrados) == 0:
print("Não foram encontrados dados para essa escolha.")
return
doses, classificações, contagens = preparar_contagens(filtrados)
for classificação in classificações:
numeros = [contagens[dose][classificação] for dose in doses]
plt.plot(doses, numeros, marker="o", label=classificação)
plt.title(f"{np_escolhida} - tempo de exposição: {tempo}")
plt.xlabel("Dose")
plt.ylabel("Número de amostras")
plt.legend(title="Classificação")
plt.tight_layout()
plt.xscale("log")
plt.ylim(bottom=0)
plt.show()
def bars_graphics(dados):
filtrados, np_escolhida, tempo = filtrar_dados(dados)
if not filtrados:
print("Não foram encontrados dados para essa escolha.")
return
doses, classificações, contagens = preparar_contagens(filtrados)
plt.figure(figsize=(12, 6))
posições = list(range(len(doses)))
largura = 0.8 / len(classificações)
for numero, classificação in enumerate(classificações):
numeros = [contagens[dose][classificação] for dose in doses]
deslocamento = (numero - (len(classificações) - 1) / 2) * largura
novas_posições = [posição + deslocamento for posição in posições]
plt.bar(novas_posições, numeros, width=largura, label=classificação)
plt.title(f"{np_escolhida} - tempo de exposição: {tempo}")
plt.xlabel("Dose")
plt.ylabel("Número de amostras")
plt.xticks(posições, [str(dose) for dose in doses], rotation=45, ha="right")
plt.legend(title="Classificação")
plt.tight_layout()
plt.show()
def main():
with open(ficheiro, newline="", encoding="utf-8-sig") as ficheiros:
leitor = csv.DictReader(ficheiros)
dados = list(leitor)
option = "0"
while option != "4":
print("\nselect one: ")
print("1-select sample: ")
print("2-line graphics: ")
print("3-bars graphics: ")
print("4-exit: ")
option = input("option: ")
if option == "1":
select_sample(dados)
elif option == "2":
line_graphics(dados)
elif option == "3":
bars_graphics(dados)
elif option == "4":
print("adeus")
break
else:
print("invalid option")
main()
