#notas = []
#for i in range(10):
    #nota = float(input("Digite nota:"))
    #notas.append(nota)

#maior_nota = max(notas)
#print(f"Maior nota: {maior_nota:.0f}")



















idades = []
idade = int(input("Digite uma idade: "))
while idade !=0:
    idades.append(idade)
    idade = int(input("Digite uma idade: "))

if len(idades) > 0:
    quantidade = len(idades)
    media = sum(idades) / quantidade

    print(f"Quantidade: {quantidade}")
    print(f"Média: {media:.1f}")
else:
    print("Nenhuma idade válida foi digitada.")