import json
import os

class FilesModel:
    @staticmethod
    def create(filename: str, students_data = []):
        try:
            # 1. Validar nombre de archivo
            if not filename.lower().endswith('.json'):
                filename += '.json'
                
            # 2. Verificar existencia
            if os.path.exists(filename):
                raise FileExistsError(f"Error: El archivo '{filename}' ya existe. Use otro nombre o función 'update'.")
            
            # 3. Validar estructura de datos
            if not isinstance(students_data, list):
                raise ValueError("Los datos deben ser una lista de estudiantes")
            
            # 4. Escribir archivo
            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(students_data, file, indent=4, ensure_ascii=False)
                
            print(f"✓ Archivo '{filename}' creado con {len(students_data)} registros.")
            
        except FileExistsError as e:
            print(f"⛔ {str(e)}")
        except json.JSONEncodeError:
            print("⛔ Error: Formato de datos no convertible a JSON")
        except PermissionError:
            print(f"⛔ Error: Sin permisos para escribir en '{filename}'")
        except Exception as e:
            print(f"⛔ Error inesperado: {type(e).__name__} - {str(e)}")
    
    @staticmethod
    def add(filename: str, new_students = []):
        try:
            # 1. Validar nombre de archivo
            if not filename.lower().endswith('.json'):
                filename += '.json'
                
            # 2. Verificar que el archivo exista
            if not os.path.exists(filename):
                raise FileNotFoundError(f"El archivo '{filename}' no existe. Use 'create()' primero.")
            
            # 3. Validar nuevos datos
            if not isinstance(new_students, list):
                raise ValueError("Los nuevos datos deben ser una lista")
            
            # 4. Leer datos existentes
            with open(filename, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
            
            # 5. Combinar datos
            combined_data = existing_data + new_students
            
            # 6. Guardar datos actualizados
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(combined_data, f, indent=4, ensure_ascii=False)
                
            print(f"✓ {len(new_students)} estudiantes agregados a '{filename}' (Total: {len(combined_data)})")
            
        except json.JSONDecodeError:
            print("⛔ Error: El archivo no tiene formato JSON válido")
        except Exception as e:
            print(f"⛔ Error al agregar datos: {type(e).__name__} - {str(e)}")
    
    @staticmethod
    def delete(filename: str, value: str):
        try:
            if not filename.lower().endswith('.json'):
                filename += '.json'
            
            with open(filename, 'r+', encoding='utf-8') as f:
                students = json.load(f)
                original_count = len(students)
                
                # Filtrar estudiantes (mantener los que NO coincidan)
                students = [s for s in students if s["record"] != value]
                
                if len(students) == original_count:
                    return False  # No se eliminó nada
            
                # Reescribir archivo
                f.seek(0)
                json.dump(students, f, indent=4, ensure_ascii=False)
                f.truncate()

                return True
        except Exception as e:
            raise Exception(f"Error al eliminar: {str(e)}")
    

    @staticmethod
    def searchStudent(filename: str, criteria: str, value: str):
        """Busca un estudiante en el archivo"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                students = json.load(f)
                
                if criteria == "1":  # Buscar por nombre
                    return next((s for s in students if value.lower() in s["name"].lower()), None)
                else:  # Buscar por registro
                    return next((s for s in students if s["record"] == value), None)
                    
        except FileNotFoundError:
            raise Exception("El archivo no existe")
        except json.JSONDecodeError:
            raise Exception("Error leyendo el archivo JSON")

    @staticmethod
    def read(filename: str):
        try:
            # 1. Validar extensión .json
            if not filename.lower().endswith('.json'):
                filename += '.json'
                
            # 2. Verificar que el archivo exista
            if not os.path.exists(filename):
                raise FileNotFoundError(f"El archivo '{filename}' no existe")
            
            # 3. Leer y parsear el archivo
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                # 4. Validar estructura básica
                if not isinstance(data, list):
                    raise ValueError("El archivo no contiene una lista de estudiantes")
                    
                return data
                
        except json.JSONDecodeError:
            raise ValueError("El archivo no tiene formato JSON válido")
        except Exception as e:
            raise Exception(f"Error al leer archivo: {str(e)}")
    
    @staticmethod
    def update_average(filename: str, record: str, new_average: float) -> bool:
        try:
            # Asegurar extensión .json
            if not filename.lower().endswith('.json'):
                filename += '.json'
            
            with open(filename, 'r+', encoding='utf-8') as f:
                students = json.load(f)
                updated = False
                
                # Buscar y actualizar
                for student in students:
                    if student["record"] == record:
                        student["average"] = new_average
                        updated = True
                        break
                
                if updated:
                    # Reescribir archivo
                    f.seek(0)
                    json.dump(students, f, indent=4, ensure_ascii=False)
                    f.truncate()
                
                return updated
                
        except Exception as e:
            raise Exception(f"Error al actualizar: {str(e)}")