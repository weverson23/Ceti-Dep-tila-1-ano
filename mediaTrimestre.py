#Receber 3 notas e calcular a média do trimeste


#entrada
aluno = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

#processamento
media = (nota1 + nota2 + nota3) / 3

#saída
print(f"A média do {aluno} é {media:.3f}")