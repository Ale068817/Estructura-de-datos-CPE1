class Paciente:
    def __init__(self, cedula, nombre, edad, telefono):
        self.cedula = cedula
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono

    def __str__(self):
        return f"{self.nombre} (CI: {self.cedula})"


class Turno:
    def __init__(self, id_turno, paciente, fecha, hora):
        self.id_turno = id_turno
        self.paciente = paciente
        self.fecha = fecha
        self.hora = hora

    def __str__(self):
        return f"Turno #{self.id_turno}: {self.paciente.nombre} - {self.fecha} a las {self.hora}"


class Clinica:
    def __init__(self):
        self.turnos = []  # Lista de objetos Turno
        self.pacientes_registrados = {}  # Diccionario para búsqueda rápida por CI
        self.contador_turnos = 1

    def registrar_paciente(self, cedula, nombre, edad, telefono):
        if cedula in self.pacientes_registrados:
            print("El paciente ya está registrado.")
            return self.pacientes_registrados[cedula]

        nuevo_paciente = Paciente(cedula, nombre, edad, telefono)
        self.pacientes_registrados[cedula] = nuevo_paciente
        print(f"Paciente {nombre} registrado exitosamente.")
        return nuevo_paciente

    def agendar_turno(self, cedula, fecha, hora):
        if cedula not in self.pacientes_registrados:
            print("Error: Paciente no registrado. Regístrelo primero.")
            return

        # Verificar disponibilidad simple (no solapar misma fecha y hora)
        for turno in self.turnos:
            if turno.fecha == fecha and turno.hora == hora:
                print("Error: El horario ya está ocupado.")
                return

        paciente = self.pacientes_registrados[cedula]
        nuevo_turno = Turno(self.contador_turnos, paciente, fecha, hora)
        self.turnos.append(nuevo_turno)
        self.contador_turnos += 1
        print("Turno agendado correctamente.")

    def consultar_turnos(self):
        if not self.turnos:
            print("No hay turnos agendados.")
            return

        print("\n--- REPORTE DE TURNOS ---")
        for turno in self.turnos:
            print(turno)
        print("-------------------------\n")


# Simulación de uso
if __name__ == "__main__":
    mi_clinica = Clinica()

    # Registro
    mi_clinica.registrar_paciente("1712345678", "Juan Pérez", 30, "0991234567")
    mi_clinica.registrar_paciente("1787654321", "María López", 25, "0987654321")

    # Agendamiento
    mi_clinica.agendar_turno("1712345678", "2026-06-23", "10:00")
    mi_clinica.agendar_turno("1787654321", "2026-06-23", "11:00")

    # Consulta
    mi_clinica.consultar_turnos()