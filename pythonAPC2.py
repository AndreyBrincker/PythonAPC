import print


class Academico:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso

academico1 = Academico("Ana", 20, "Sistema da Informação")
academico2 = Academico("Maria",22, "Engenharia de Software")

print(academico1._dict_)
print("Nome de academico1: "+ academico1.nome)

print(academico2._dict_)
print("Curso de academico2: "+ academico2.curso)