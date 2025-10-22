import socket
import csv
import json
import os

ARCHIVO_NRC = 'nrcs.csv'

def inicializar_nrc_csv():
    """Inicializa el archivo CSV de NRCs si no existe"""
    if not os.path.exists(ARCHIVO_NRC):
        with open(ARCHIVO_NRC, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['NRC', 'Materia'])
            # Agregar algunos NRCs de ejemplo
            writer.writerow(['MAT101', 'Matematicas Basicas'])
            writer.writerow(['FIS201', 'Fisica General'])
            writer.writerow(['PRG301', 'Programacion Avanzada'])
            writer.writerow(['BDD401', 'Bases de Datos'])
            writer.writerow(['APD501', 'Aplicaciones Distribuidas'])

def buscar_nrc(nrc):
    """Busca un NRC en el archivo CSV"""
    try:
        with open(ARCHIVO_NRC, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['NRC'] == nrc:
                    return {"status": "ok", "data": row}
            return {"status": "not_found", "mensaje": f"NRC {nrc} no encontrado"}
    except Exception as e:
        return {"status": "error", "mensaje": str(e)}

def listar_nrcs():
    """Lista todos los NRCs disponibles"""
    try:
        with open(ARCHIVO_NRC, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = list(reader)
        return {"status": "ok", "data": data}
    except Exception as e:
        return {"status": "error", "mensaje": str(e)}

def procesar_comando_nrc(comando):
    """Procesa el comando recibido del cliente"""
    partes = comando.strip().split('|')
    op = partes[0]
    
    if op == 'BUSCAR_NRC' and len(partes) == 2:
        return buscar_nrc(partes[1])
    elif op == 'LISTAR_NRC':
        return listar_nrcs()
    else:
        return {"status": "error", "mensaje": "Comando inválido"}

# Configuración del servidor de NRCs
inicializar_nrc_csv()
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 12346))
server_socket.listen(5)
print("Servidor de NRCs escuchando en puerto 12346...")

try:
    while True:
        client_socket, addr = server_socket.accept()
        print(f"Consulta NRC desde {addr}")
        data = client_socket.recv(1024).decode('utf-8')
        if data:
            respuesta = procesar_comando_nrc(data)
            client_socket.send(json.dumps(respuesta).encode('utf-8'))
        client_socket.close()
        print(f"Consulta procesada para {addr}")
except KeyboardInterrupt:
    print("\nServidor de NRCs detenido.")
finally:
    server_socket.close()
