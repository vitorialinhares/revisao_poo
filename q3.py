#encapsulamento

class Paciente:
    def __init__(self, nome, cpf, idade):
        self.nome = nome
        self.cpf = cpf
        self.__idade = 0
        self.idade = idade

    @property
    def idade(self):
        return self.__idade
    @idade.setter
    def idade(self, numero):
        if numero <0:
            print("Idade inválida")
        else:
            self.__idade = numero

    def exibir_dados(self):
        print(f"Nome: {self.nome}, CPF: {self.cpf}, Idade: {self.idade}")

class Medico:
    def __init__(self, nome, crm, especialidade):
        self.nome = nome
        self.crm = crm
        self.especialidade = especialidade

    def __str__(self):
        return f"Nome: {self.nome}, CRM: {self.crm}, Especialidade: {self.especialidade}"


paciente1 = Paciente("Bruna", "122.222.345-00", -2)
paciente1.exibir_dados()

medico1 = Medico("Dra. Débora", "12345", "Pediatria")
print(medico1)