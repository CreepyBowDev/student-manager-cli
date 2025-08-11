from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

class FilesVisual:
    @staticmethod
    def showMenu():  # Retorna la opción seleccionada
        console.clear()
        console.print(Panel("[bold magenta]BIENVENIDO AL SISTEMA[/]", title="[green]Inicio"))
        
        table = Table(title="[cyan]Menu de Opciones")
        table.add_column("N°", justify="center", style="bold")
        table.add_column("Acción", justify="left")
        table.add_row("1", "Crear archivo JSON")
        table.add_row("2", "Agregar datos a un archivo JSON")
        table.add_row("3", "Eliminar un dato de unr archivo JSON")
        table.add_row("4", "Mostra Datos de los estudiantes")
        table.add_row("5", "Buscar estudiante")
        table.add_row("6", "Cambiar el promedio de un estudiante")
        table.add_row("7", "Salir")

        
        console.print(table)
        console.print("[bold yellow]Seleccione una opción:[/]", end = " ")
        return input()
    
    @staticmethod
    def deleteMenu(): #Retorna la opccion a eliminar
        console.clear()
        table = Table(title="[cyan]Menu de Opciones")
        table.add_column("N°", justify="center",style="bold")
        table.add_column("Buscar por: ", justify="left")
        table.add_row("1", "Nombre")
        table.add_row("2", "N° de Registro")
        console.print(table)
        console.print("[bold yellow]Seleccione una opción:[/]", end = " ")
        return input()

    @staticmethod
    def getData():
        """Recoge datos de UN estudiante"""
        console.print("[bold yellow]Ingrese los datos:[/]")
        name = input("Nombre: ")
        average = float(input("[bold yellow]Promedio (PPA): "))
        record = input("[bold yellow]N° Registro: ")
        console.print("[bold yellow]Fecha de nacimiento: ")
        day = input("[bold yellow]Dia (DD): ")
        month = input("[bold yellow]Mes (MM): ")
        year = input("[bold yellow]Año (YYYY): ")
        date = f"{day}-{month}-{year}"
        return name, average, record, date
    
    @staticmethod
    def getAmount():
        console.print("[bold yellow]Ingrese la cantidad de estudiantes que desea agregar:", end = " ")
        amount = input()
        return amount

    @staticmethod
    def getFileName():
        console.print("[bold yellow]Nombre del archivo (sin .json):", end = " ")
        name = input()
        return f"{name}.json"
    
    @staticmethod
    def getName():
        console.print("[bold yellow]Ingrese el nombre del estudiante:", end = " ")
        name = input()
        return name
    
    @staticmethod
    def getRecord():
        console.print("[bold yellow]Ingrese el numero de registro del estudiante:", end = " ")
        record = input()
        return record
    
    @staticmethod
    def showSingleStudent(student):
        """Muestra un estudiante en formato de tabla"""
        if not student:
            print("\n[red]No se encontró el estudiante[/]")
            return
        
        console = Console()
        table = Table(title="[bold magenta]DETALLE DEL ESTUDIANTE[/]", show_header=True, header_style="bold cyan")
        table.add_column("Campo", style="green")
        table.add_column("Valor", style="yellow")
        
        table.add_row("Nombre", student["name"])
        table.add_row("Promedio", str(student["average"]))
        table.add_row("N° Registro", student["record"])
        table.add_row("Fecha Nacimiento", student["date"])
        
        console.print(table)
        input("\n[bold yellow]Presione Enter para continuar...[/]")

    @staticmethod
    def showStudentsTable(students_data):
        """Muestra los datos de estudiantes en una tabla con estilo"""
        console.clear()
        console.print(Panel("[bold magenta]REGISTRO DE ESTUDIANTES[/]", title="[green]Datos"))
        
        table = Table(title="[cyan]Listado de Estudiantes", show_header=True, header_style="bold magenta")
        
        # Columnas
        table.add_column("Nombre", style="cyan", width=20)
        table.add_column("Promedio", justify="center", style="green")
        table.add_column("Registro", justify="center", style="yellow")
        table.add_column("Fecha Nac.", justify="center", style="red")
        
        # Filas con datos
        for student in students_data:
            table.add_row(
                student["name"],
                str(student["average"]),
                student["record"],
                student["date"]
            )
        
        console.print(table)
        input("\n[bold yellow]Presione Enter para continuar...[/]")

    @staticmethod
    def newAverage():
        console.print("[bold yellow]Ingrese el promedio del estudiante:", end = " ")
        average = input()
        return average

