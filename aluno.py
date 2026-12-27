class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []
        self.media = 0
        self.maior_nota = 0
        self.menor_nota = 0
        self.tem_maior_nota = False
        self.tem_menor_nota = False
        self.tem_maior_media = False
        self.aprovado = ""
    def colocar_nota(self, n1, n2, n3):
        self.notas.append(n1)
        self.notas.append(n2)
        self.notas.append(n3)


