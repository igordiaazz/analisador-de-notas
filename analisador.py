import numpy as np

def analisar(alunos):
    notas = []
    medias = []

    for aluno in alunos:
        aluno.media = np.mean(aluno.notas)
        aluno.maior_nota = np.max(aluno.notas)
        aluno.menor_nota = np.min(aluno.notas)
        notas.append(aluno.notas)
        medias.append(aluno.media)

    maior_nota = np.max(notas)
    menor_nota = np.min(notas)
    maior_media = np.max(medias)

    media_turma = np.mean(notas)

    for aluno in alunos:
        if aluno.media == maior_media:
            aluno.tem_maior_media = True
        if aluno.maior_nota == maior_nota:
            aluno.tem_maior_nota = True
        if aluno.menor_nota == menor_nota:
            aluno.tem_menor_nota = True

    return media_turma














