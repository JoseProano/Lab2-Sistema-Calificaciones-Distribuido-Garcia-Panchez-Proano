import socket
import json

def mostrar_menu():
    """Muestra el menú de opciones al usuario"""
    print("\n--- Menú de Calificaciones ---")
    print("1. Agregar calificación")
    print("2. Buscar por ID")
    print("3. Actualizar calificación")
    print("4. Listar todas")
    print("5. Eliminar por ID")
    print("6. Salir")
    return input("Elija opción: ")

def enviar_comando(comando):
    """Envía un comando al servidor y retorna la respuesta"""
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('localhost', 12345))
        client_socket.send(comando.encode('utf-8'))
        respuesta = client_socket.recv(1024).decode('utf-8')
        client_socket.close()
        return json.loads(respuesta)
    except ConnectionRefusedError:
        return {"status": "error", "mensaje": "No se pudo conectar al servidor. Verifique que esté ejecutándose."}
    except Exception as e:
        return {"status": "error", "mensaje": f"Error de conexión: {str(e)}"}

# Bucle principal del cliente
while True:
    opcion = mostrar_menu()
    
    if opcion == '1':
        id_est = input("ID: ")
        nombre = input("Nombre: ")
        materia = input("Materia: ")
        calif = input("Calificación (0-20): ")
        res = enviar_comando(f"AGREGAR|{id_est}|{nombre}|{materia}|{calif}")
        print(res['mensaje'])
        
    elif opcion == '2':
        id_est = input("ID: ")
        res = enviar_comando(f"BUSCAR|{id_est}")
        if res['status'] == 'ok':
            print(f"Nombre: {res['data']['Nombre']}, Materia: {res['data']['Materia']}, Calificación: {res['data']['Calificacion']}")
        else:
            print(res['mensaje'])
            
    elif opcion == '3':
        id_est = input("ID: ")
        nueva_calif = input("Nueva calificación: ")
        res = enviar_comando(f"ACTUALIZAR|{id_est}|{nueva_calif}")
        print(res['mensaje'])
        
    elif opcion == '4':
        res = enviar_comando("LISTAR")
        if res['status'] == 'ok':
            if len(res['data']) == 0:
                print("No hay calificaciones registradas.")
            else:
                print("\n--- Lista de Calificaciones ---")
                for row in res['data']:
                    print(f"ID: {row['ID_Estudiante']}, Nombre: {row['Nombre']}, Materia: {row['Materia']}, Calificación: {row['Calificacion']}")
        else:
            print(res['mensaje'])
            
    elif opcion == '5':
        id_est = input("ID: ")
        res = enviar_comando(f"ELIMINAR|{id_est}")
        print(res['mensaje'])
        
    elif opcion == '6':
        print("Saliendo del sistema...")
        break
        
    else:
        print("Opción inválida")
