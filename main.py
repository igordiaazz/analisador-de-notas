from numpy.ma.core import argsort

from aluno import Aluno
from grafico import mostrar_grafico
from analisador import analisar
import numpy as np

while True:
    print("---ANALISADOR DE NOTAS---")

    alunos = []

    quantos_alunos = int(input("Insira a quantidade de alunos (0 para sair): "))

    if quantos_alunos == 0:
        print("Saindo...")
        break

    for i in range(quantos_alunos):
        nome = input("Nome do aluno: ").title()
        nota1 = float(input("Nota 1: "))
        nota2 = float(input("Nota 2: "))
        nota3 = float(input("Nota 3: "))

        if nota1 > 10 or nota1 < 0:
            print("Alerta: Insira um valor entre 0 e 10")
            continue
        elif nota2 > 10 or nota2 < 0:
            print("Alerta: Insira um valor entre 0 e 10")
            continue
        elif nota3 > 10 or nota3 < 0:
            print("Alerta: Insira um valor entre 0 e 10")
            continue

        aluno_cadastrado = Aluno(nome)
        aluno_cadastrado.colocar_nota(nota1, nota2, nota3)
        alunos.append(aluno_cadastrado)

    media_turma = analisar(alunos)

    print("---INDIVIDUAL---")
    for aluno in  alunos:
        print(f"{aluno.nome} | Média: {aluno.media:.2f} | Maior: {aluno.maior_nota} | Menor: {aluno.menor_nota}")

    print("---TODOS---")
    print(f"Média geral: {media_turma:.2f}")
    for aluno in alunos:
        if aluno.tem_maior_nota:
            print(f"Maior nota: {aluno.maior_nota} ({aluno.nome})")
    for aluno in alunos:
        if aluno.tem_menor_nota:
            print(f"Menor nota: {aluno.menor_nota} ({aluno.nome})")
    for aluno in alunos:
        if aluno.tem_maior_media:
            print(f"Maior média: {aluno.media:.2f} ({aluno.nome})")

    aprovados = 0
    reprovados = 0

    print("---STATUS---")
    for aluno in alunos:
        if aluno.media >= 6:
            aluno.aprovado = "Aprovado"
            aprovados += 1
        else:
            aluno.aprovado = "Reprovado"
            reprovados += 1
        print(f"{aluno.nome} | {aluno.aprovado}")
    print(f"Aprovados: {aprovados} | Reprovados: {reprovados}")
    mostrar_grafico(alunos)

    medias = []

    print("---MÉDIAS---")
    for aluno in alunos:
        medias = np.append(medias, aluno.media)
    indices = np.argsort(medias)
    for indice in indices:
        aluno = alunos[indice]
        print(f"{aluno.nome} | Média: {aluno.media:.2}")









