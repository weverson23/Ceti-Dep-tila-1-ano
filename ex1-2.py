#Digite um número inteiro de 4 dígitos e separe
#as unidades, dezenas, centenas e milhar

#entrada
num = int(input("Digite um número de 4 dígitos: "))

#processamento
milhar = num // 1000
centena = (num % 1000) // 100
dezena = ((num % 1000) % 100) // 10
unidade = ((num % 1000) % 100) % 10

#saída
print("\n")
print(f"{milhar} milhar(es)")
print(f"{centena} centena(s)")
print(f"{dezena} dezena(s)")
print(f"{unidade} unidade(s)")
