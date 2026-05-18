#composição e agregação

class Paciente:
    def __init__(self, nome, cpf, idade):
        self.nome = nome
        self.cpf = cpf
        self.idade = idade

class Medico:
    def __init__(self, nome, crm, especialidade):
        self.nome = nome
        self.crm = crm
        self.especialidade = especialidade

class Clinica:
    def __init__(self, nome):
        self.nome = nome
        self.lista_pacientes = []
        self.lista_medicos = []

    def adicionar_paciente(self, paciente):
        self.lista_pacientes.append(paciente)

    def adicionar_medico(self, medico):
        self.lista_medicos.append(medico)

class Consulta:
    def __init__(self, paciente, medico, data_consulta, horario):
        self.paciente = paciente
        self.medico = medico
        self.data_consulta = data_consulta
        self.horario = horario

    def exibir_dados(self):
        print(f"Consulta agendada!\nPaciente: {self.paciente.nome}\nMédico: {self.medico.nome}\nEspecialidade: {self.medico.especialidade}\nData: {self.data_consulta}\nHorário: {self.horario}")


paciente1 = Paciente("Bruna")
paciente2 = Paciente("Luís")

medico1 = Medico("Dr. Davi", "Dermatologia")
medico2 = Medico("Dra. Fátima", "Nutrição")

clinica = Clinica("Clínica Saúde Nova")

clinica.adicionar_paciente(paciente1)
clinica.adicionar_paciente(paciente2)

clinica.adicionar_medico(medico1)
clinica.adicionar_medico(medico2)

consulta1 = Consulta(paciente1, medico2, "18/05/2026", "13:00")

consulta1.exibir_dados()
