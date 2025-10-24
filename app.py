from aluno import Aluno
from disciplina import Disciplina

# cirar um aluno
jailson = Aluno('Jailson Mendes', '123456', 'Engenharia de Software')

nome_jailson = jailson.get_name()
print(nome_jailson)

# criar as disciplinas
front_end = Disciplina('front-end', 'Prof. Russi')
back_end = Disciplina('back-end', 'Prof. Erick')

front_end.exibir_infos()
back_end.exibir_infos()


# matricular o aluno na disciplina
jailson.matricular(front_end)
jailson.matricular(back_end)

jailson.exibir_boletim()
