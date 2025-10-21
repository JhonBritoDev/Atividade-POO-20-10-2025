lista = [10, 20, 30, 40, 50]

print(lista)

print("primeiro elemento:", lista[0])
print("elemento do meio:", lista[len(lista)//2])
print("último elemento:", lista[-1])

lista [0] = 100
print("lista após modificação:", lista)
indice = 1
novovalor = input("Insira um novo número")
lista[indice] = novovalor

print("lista após modificação:", lista)

lista.remove(100)

print("lista após remoção:", lista)

lista