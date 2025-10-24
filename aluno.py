from disciplina import Disciplina

class Aluno:
    def __init__(self, nome_param, matricula, curso):
        self.nome = nome_param
        self.matricula = matricula
        self.curso = curso
        self.disciplinas = []
        self.notas_por_disciplina = {}

    def get_name(self):
      return self.nome

    def matricular(self, disciplina: Disciplina):
       self.disciplinas.append(disciplina)
       self.notas_por_disciplina.setdefault(disciplina.nome, [])

    def exibir_boletim(self):
       print(self.disciplinas)
       print(self.notas_por_disciplina)
