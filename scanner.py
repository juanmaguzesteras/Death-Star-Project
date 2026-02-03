import os
import platform
from ping3 import ping, verbose_ping
import socket

# Función para obtener la dirección IP local
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(0)
    try:
        # Se conecta a un servidor externo para obtener la IP local
        s.connect(('10.254.254.254', 1))
        local_ip = s.getsockname()[0]
    except Exception:
        local_ip = '127.0.0.1'  # Si no se puede obtener la IP, retorna localhost
    finally:
        s.close()
    return local_ip

# Función para escanear la red local
def scan_network():
    local_ip = get_local_ip()
    print(f"IP local: {local_ip}")
    
    # Obtenemos el rango de la IP local
    ip_parts = local_ip.split('.')
    network_base = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}."
    
    print(f"Escaneando la red local: {network_base}X...")

    # Escanear direcciones IP de la red local (de 1 a 254)
    active_ips = []
    for i in range(1, 255):
        ip = f"{network_base}{i}"
        
        # Realizamos el ping
        response = ping(ip, timeout=1)
        
        if response is not None:
            print(f"Dispositivo activo encontrado: {ip}")
            active_ips.append(ip)
    
    print("\nEscaneo finalizado.")
    print(f"Dispositivos activos encontrados: {len(active_ips)}")
    for ip in active_ips:
        print(ip)

# Ejecutar el escáner de red
if __name__ == "__main__":
    scan_network()
