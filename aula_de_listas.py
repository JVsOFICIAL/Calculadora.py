# finaização do assunto de vetores aula passada
# Aula passada: vimos como criar variaveis vetores
# nome_da_variavel_lista = ["conteúdo das listas"]
# nome_da_variavel_lista_num = [1,2,3,4,5,6.0,7.0]
# # e tambem vimos como usar item por item das listas
# print(nome_da_variavel_lista_num[0:2:1])
# e tambemvimos a diferença entre quicksort e bubblesort
# quicksort = ele analisa e pega apenas valores com tamanhos diferentes
# ou seja ele é otimizado
# bubblesort = não é otimizado, e verifica item por item da lista
# para realizar um ordenamento








# como verificar ou mostraritens de uma lista 
# apartir dos indices
# append
# é o resposavel por adicionar elementos
# dentro da minha lista
# ex:
# listas vazia com nomes 
# nomes = []
# # adicionar itens
# nomes.append("Dionisio")
# nomes.append("Brayan")
# nomes.append("Emanuel")
# print(nomes)

# num = []
# # adicionar itens
# num.append(12)
# num.append(23)
# num.append(56)
# print(num)





# Insert
# tambem adicionar elementos
# porem a diferença é que é possível
# adicionar na posição desejada dos indices 
# ex:       0       1       2
# frutas = ["Maçã","Banana","Uva"]

# # adicionar uma fruta na posição 1
# frutas.insert(1,"laranja")
# print(frutas)










# comandos que removem elementos de uma lista
# comando REMOVE e comando POP

# cores = ["Azul","Verde","Preto","Branco"]

# # Remove pelo nome (lé automatico os itens da lista)
# cores.remove("Preto")
# print(cores)
# # Remove pela posição
# cores.pop(2)
# print(cores)









#nome = ["D","i","o","n","i","s","i","o"]

# for i in nome:
#     print(i)

# sum
# num = [1,2,3,4,5,6,7,8]
# soma = sum(num)
# print(soma)

# sort - ordena os numeros de maneira crescente
notas = [7,3,10,5,8]
# notas.sort()
notas.sort(reverse=True)
print(notas)