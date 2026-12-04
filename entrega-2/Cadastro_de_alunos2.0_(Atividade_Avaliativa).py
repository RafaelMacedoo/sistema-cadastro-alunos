turma = []
maiormed = 0
menormed = 10
nomemaior = ''
nomemenor = ''
soma = 0
while True:
    nome = input('Qual o nome do aluno? ')
    nota1 = float(input('1° Nota: '))
    nota2 = float(input('2° Nota: '))
    media = (nota1 + nota2) / 2
    turma.append([nome, nota1, nota2, media])
    while True:
        resp = input('Deseja continuar? [Sim/Não] ').upper().strip()[0]
        if resp in 'SN':
            break
        print('Resposta Inválida! Digite apenas Sim ou Não.')
    if resp == 'N':
        break
for aluno in turma:
    soma += aluno[3]
mediaturma = soma / len(turma)

print('-'*50)
print(f'{'N°':<4}{'Nome':<8}{'Nota 1':>10}{'Nota 2':>10}{'Média':>8}')
for i, a in enumerate(turma):
    print(f'{i:<4}{a[0]:<8}{a[1]:>10.1f}{a[2]:>10.1f}{a[3]:>8.1f}')

for aluno in turma:
    if aluno[3] > maiormed:
        maiormed = aluno[3]
        nomemaior = aluno[0]

    if aluno[3] < menormed:
        menormed = aluno[3]
        nomemenor = aluno[0]

print('-' *50)
print(f'A quantidade de alunos na turma é {len(turma)}')
print(f'A média da turma é {mediaturma:.1f}')
print(f'Maior média: {maiormed:.1f} - Aluno: {nomemaior}')
print(f'Menor média: {menormed:.1f} - Aluno: {nomemenor}')
print('-' *50)
print('>>>> Programa Encerrado! <<<<')
