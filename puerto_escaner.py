import socket
import time


def escanear_puertos(host, puertos):
    print(f"\n Escaneando {host}...\n")

    for puerto in puertos:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # Tiempo de espera por cada puerto
        resultado = s.connect_ex((host, puerto))
        if resultado == 0:
            print(f" Puerto {puerto} [ABIERTO]")
        else:
            print(f" Puerto {puerto} [CERRADO]")
        s.close()
        time.sleep(0.05)


if __name__ == "__main__":
    print("=== ESCANER DE PUERTOS TCP ===")
    objetivo = input(" Ingresa la IP o dominio a escanear: ")


    # Puertos comunes
    puertos_comunes = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 
                       443, 445, 993, 995, 1723, 3306, 3389, 8080]
    

    escanear_puertos(objetivo, puertos_comunes)