from FilesVisual import FilesVisual 
from FilesModel import FilesModel

class FilesControl:
    def __init__(self):
        self.view = FilesVisual()
        self.model = FilesModel()

    def handle_menu(self):
        while True:
            option = self.view.showMenu()
            if option == "1":
                name = self.view.getFileName()
                amount = self.view.getAmount()
                self.create(name, amount)
            elif option == "2":
                name = self.view.getFileName()
                amount = self.view.getAmount()
                self.add(name, amount)
            elif option == "3":
                filename = self.view.getFileName()
                record = self.view.getRecord()
                self.delete(filename, record)
            elif option == "4":
                filename = self.view.getFileName()
                self.showStudents(filename)
            elif option == "5":
                filename = self.view.getFileName()
                criteria = self.view.deleteMenu()
                self.searchStudent(filename, criteria)
            elif option == "6":
                filename = self.view.getFileName()
                record = self.view.getRecord()
                avg = self.view.newAverage()
                self.update_student(filename, record, avg)
            elif option == "7":
                break
            else:
                print("Opción inválida")

    def create(self, route, amount):
        students = []
        
        # Manejo de errores para 'amount'
        try:
            amount = int(amount)
        except ValueError:
            print("Por favor ingrese un número válido para la cantidad de estudiantes.")
            return
        
        # Manejo de errores para la creación de estudiantes
        for i in range(amount):
            try:
                inputName, inputAverage, inputRecord, inputDate = FilesVisual.getData()
                
                # Validación de datos de entrada
                try:
                    # Asegurarse de que el promedio es un número válido
                    inputAverage = float(inputAverage)
                except ValueError:
                    print(f"El promedio ingresado para el estudiante {inputName} no es válido. Intentelo de nuevo.")
                    continue  # Saltar al siguiente estudiante

                # Crear el diccionario de datos del estudiante
                data = {
                    "name": inputName,
                    "average": inputAverage,
                    "record": inputRecord,
                    "date": inputDate
                }

                # Agregar los datos del estudiante a la lista
                students.append(data)

            except Exception as e:
                print(f"Error al procesar los datos del estudiante {i+1}: {e}")
                continue  # Si hay error, continuar con el siguiente estudiante
        
        # Manejo de errores al guardar los datos
        try:
            FilesModel.create(route, students)
            print(f"{amount} estudiantes han sido agregados correctamente.")
        except IOError:
            print("Hubo un problema al guardar los datos en el archivo.")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")
    
    def add(self, filename, amount):
        try:   
            # 1. Obtener nuevos estudiantes
            try:
                amount = int(amount)
            except ValueError:
                print("Por favor ingrese un número válido para la cantidad de estudiantes.")
                return
            students = []
            for i in range(amount):
                try:
                    inputName, inputAverage, inputRecord, inputDate = FilesVisual.getData()
                    
                    # Validación de datos de entrada
                    try:
                        # Asegurarse de que el promedio es un número válido
                        inputAverage = float(inputAverage)
                    except ValueError:
                        print(f"El promedio ingresado para el estudiante {inputName} no es válido. Intentelo de nuevo.")
                        continue  # Saltar al siguiente estudiante

                    # Crear el diccionario de datos del estudiante
                    data = {
                        "name": inputName,
                        "average": inputAverage,
                        "record": inputRecord,
                        "date": inputDate
                    }

                    # Agregar los datos del estudiante a la lista
                    students.append(data)

                except Exception as e:
                    print(f"Error al procesar los datos del estudiante {i+1}: {e}")
                    continue  # Si hay error, continuar con el siguiente estudiante
                
                # 2. Llamar al modelo
            self.model.add(filename, students)
        except Exception as e:
            print(f"⛔ Error crítico: {str(e)}")
    
    def delete(self, filename, record):
        try: 
            if self.model.delete(filename, record):
                print(f"✓ Estudiante eliminado exitosamente de {filename}")
            else:
                print("⚠ No se encontró ningún estudiante con esos datos")
                
        except FileNotFoundError:
            print("⛔ Error: El archivo no existe")
        except Exception as e:
            print(f"⛔ Error al eliminar: {str(e)}")
    
    def searchStudent(self, filename, criteria):
        """Controla el proceso de búsqueda"""
        try:
            if criteria == "1":
                value = self.view.getName()
            elif criteria == "2":
                value = self.view.getRecord()
            else:
                print("⛔Valor Invalido")
            
            student = self.model.searchStudent(filename, criteria, value)
            self.view.showSingleStudent(student)
            
        except Exception as e:
            print(f"\n[red]Error: {str(e)}[/]")

    def showStudents(self, filename):
        try:
            students = self.model.read(filename)  # Asume que tienes este método en el modelo
            self.view.showStudentsTable(students)
        except FileNotFoundError:
            print("Error: Archivo no encontrado")
        except Exception as e:
            print(f"Error al leer archivo: {str(e)}")
    
    def update_student(self, filename, record, new_avg):
        """Maneja la actualización del promedio"""
        try:
            #Llamar al modelo
            if self.model.update_average(filename, record, float(new_avg)):
                print("✓ Promedio actualizado exitosamente")
            else:
                print("⚠ No se encontró el número de registro")
                
        except ValueError:
            print("Error: Ingrese un número válido para el promedio")
        except Exception as e:
            print(f"Error: {str(e)}")

            

