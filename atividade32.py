# O sistema deve ler a média e a frequência do aluno. 
# Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário, estará reprovado. Mostre a situação final.

media = float(input("Digite aqui a média do aluno: "))
frequencia = int(input(f"Digite aqui a porcentagem de frequência do aluno:"))

if media >= 7 and frequencia >= 75:
    print("Aprovado!")
else:
    print("Reprovado.")
    