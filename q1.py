#classes, atributos e métodos

class Paciente:
    def __init__(self, nome, cpf, idade):
        self.nome = nome
        self.cpf = cpf
        self.idade = idade
    
    def exibir_dados(self):
        print(f"Nome: {self.nome}, CPF: {self.cpf}, Idade: {self.idade}")

class Medico:
    def __init__(self, nome, crm, especialidade):
        self.nome = nome
        self.crm = crm
        self.especialidade = especialidade


paciente1 = Paciente("Bruna", "122.222.345-00", "18 anos")
paciente1.exibir_dados()