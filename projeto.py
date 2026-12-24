nAlunos = int(input("Digite o total de alunos da turma: "))
nDisc = int(input("Digite quantas disciplinas possuem: "))

maiorM = 0
menorM = 10
aluno = 0
Paluno = 0
Ualuno = 0
somaMT = 0

while aluno < nAlunos:
    notas = 0

    for disc in range(nDisc):
        notas += float(input(f"Digite a media do aluno {aluno + 1} na matéria {disc + 1}: "))

    mediaI = notas/nDisc
    somaMT += mediaI

    if maiorM < mediaI:
        maiorM = mediaI

    if menorM > mediaI:
        menorM = mediaI

    if aluno == 0:
        Paluno = mediaI

    if aluno == nAlunos - 1:
        Ualuno = mediaI

    aluno += 1

mediaT = somaMT/nAlunos

print(f"Média da turma: {mediaT:.2f}")
print(f"Maior média Individual: {maiorM}")
print(f"Menor média Individual: {menorM}")

if mediaT < 5 or menorM < 3:
    print("Desempenho insuficiente")

else:

    if Ualuno > Paluno:

        if mediaT >= 7:
            print("Turma com desempenho consistente e positivo!")

        else:
            print("Turma com desempenho irregular!")

    elif Ualuno < Paluno:

        if mediaT < 5:
            print("Turma com queda de desempenho!")

        else:
            print("Turma com desempenho irregular!")

    elif Ualuno == Paluno:
        print("Turma com desempenho equilibrado!")

    else:
        print("Turma com desempenho irregular!")