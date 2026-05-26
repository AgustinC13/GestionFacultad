# Clase Estudiante
class Estudiante:
    contador_id = 1

    def __init__(self, nombre, apellido, matricula, carrera):
        self.id_estudiante = Estudiante.contador_id
        Estudiante.contador_id += 1

        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.carrera = carrera
        self.cursos_inscriptos = []

    def inscribirse(self, curso):
        if curso.agregar_estudiante(self):
            self.cursos_inscriptos.append(curso)
            print(f"\n{self.nombre} se inscribió en {curso.nombre}")
        else:
            print("\nNo hay cupos disponibles.")

    def darse_baja(self, curso):
        if curso in self.cursos_inscriptos:
            curso.eliminar_estudiante(self)
            self.cursos_inscriptos.remove(curso)
            print(f"\n{self.nombre} se dio de baja de {curso.nombre}")
        else:
            print("\nEl estudiante no está inscripto en ese curso.")


# Clase Curso
class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad_maxima):
        self.nombre = nombre
        self.codigo = codigo
        self.profesor = profesor
        self.capacidad_maxima = capacidad_maxima
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        if len(self.estudiantes) < self.capacidad_maxima:
            self.estudiantes.append(estudiante)
            return True
        return False

    def eliminar_estudiante(self, estudiante):
        if estudiante in self.estudiantes:
            self.estudiantes.remove(estudiante)

    def cupos_disponibles(self):
        return self.capacidad_maxima - len(self.estudiantes)


# Clase Facultad
class Facultad:
    def __init__(self):
        self.estudiantes = []
        self.cursos = []

    # Registrar estudiante
    def agregar_estudiante(self):
        nombre = input("Ingrese el nombre: ")
        apellido = input("Ingrese el apellido: ")
        matricula = input("Ingrese el número de matrícula: ")
        carrera = input("Ingrese la carrera: ")

        estudiante = Estudiante(nombre, apellido, matricula, carrera)
        self.estudiantes.append(estudiante)

        print("\nEstudiante registrado correctamente.")

    # Registrar curso
    def agregar_curso(self):
        nombre = input("Ingrese el nombre del curso: ")
        codigo = input("Ingrese el código del curso: ")
        profesor = input("Ingrese el profesor encargado: ")
        capacidad = int(input("Ingrese la capacidad máxima: "))

        curso = Curso(nombre, codigo, profesor, capacidad)
        self.cursos.append(curso)

        print("\nCurso registrado correctamente.")

    # Mostrar estudiantes
    def mostrar_estudiantes(self):
        print("\n===== LISTA DE ESTUDIANTES =====")

        if not self.estudiantes:
            print("No hay estudiantes registrados.")
            return

        for i, estudiante in enumerate(self.estudiantes):
            print(f"\n{i} - ID: {estudiante.id_estudiante}")
            print(f"Nombre: {estudiante.nombre} {estudiante.apellido}")
            print(f"Matrícula: {estudiante.matricula}")
            print(f"Carrera: {estudiante.carrera}")

            if estudiante.cursos_inscriptos:
                print("Cursos inscriptos:")

                for curso in estudiante.cursos_inscriptos:
                    print(f"- {curso.nombre}")
            else:
                print("No está inscripto en cursos.")

    # Mostrar cursos
    def mostrar_cursos(self):
        print("\n===== LISTA DE CURSOS =====")

        if not self.cursos:
            print("No hay cursos registrados.")
            return

        for i, curso in enumerate(self.cursos):
            print(f"\n{i} - {curso.nombre}")
            print(f"Código: {curso.codigo}")
            print(f"Profesor: {curso.profesor}")
            print(f"Inscriptos: {len(curso.estudiantes)}")
            print(f"Cupos disponibles: {curso.cupos_disponibles()}")

            if curso.estudiantes:
                print("Estudiantes inscriptos:")

                for estudiante in curso.estudiantes:
                    print(f"- {estudiante.nombre} {estudiante.apellido}")

    # Inscribir estudiante en curso
    def inscribir_estudiante(self):
        self.mostrar_estudiantes()

        if not self.estudiantes:
            return

        indice_estudiante = int(
            input("\nSeleccione el número del estudiante: ")
        )

        self.mostrar_cursos()

        if not self.cursos:
            return

        indice_curso = int(
            input("\nSeleccione el número del curso: ")
        )

        estudiante = self.estudiantes[indice_estudiante]
        curso = self.cursos[indice_curso]

        estudiante.inscribirse(curso)

    # Dar de baja estudiante
    def baja_curso(self):
        self.mostrar_estudiantes()

        if not self.estudiantes:
            return

        indice_estudiante = int(
            input("\nSeleccione el número del estudiante: ")
        )

        estudiante = self.estudiantes[indice_estudiante]

        if not estudiante.cursos_inscriptos:
            print("\nEl estudiante no está inscripto en cursos.")
            return

        print("\nCursos del estudiante:")

        for i, curso in enumerate(estudiante.cursos_inscriptos):
            print(f"{i} - {curso.nombre}")

        indice_curso = int(
            input("\nSeleccione el curso para darse de baja: ")
        )

        curso = estudiante.cursos_inscriptos[indice_curso]

        estudiante.darse_baja(curso)


# Programa principal
facultad = Facultad()

while True:
    print("\n========== SISTEMA DE FACULTAD ==========")
    print("1. Registrar estudiante")
    print("2. Registrar curso")
    print("3. Inscribir estudiante en curso")
    print("4. Dar de baja estudiante de curso")
    print("5. Mostrar estudiantes")
    print("6. Mostrar cursos")
    print("7. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        facultad.agregar_estudiante()

    elif opcion == "2":
        facultad.agregar_curso()

    elif opcion == "3":
        facultad.inscribir_estudiante()

    elif opcion == "4":
        facultad.baja_curso()

    elif opcion == "5":
        facultad.mostrar_estudiantes()

    elif opcion == "6":
        facultad.mostrar_cursos()

    elif opcion == "7":
        print("\nSaliendo del sistema...")
        break

    else:
        print("\nOpción inválida.")