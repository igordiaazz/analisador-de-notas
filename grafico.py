import matplotlib.pyplot as plt

def mostrar_grafico(alunos):
    nomes = []
    medias = []

    for aluno in alunos:
        nomes.append(aluno.nome)
        medias.append(aluno.media)
    plt.bar(nomes, medias)
    plt.title("Estatísticas")
    plt.xlabel("Alunos")
    plt.ylabel("Médias")
    plt.show()