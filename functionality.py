import time
import asyncio
import subprocess
from tabulate import tabulate
from bleak import BleakScanner

#Funcion reutilizable de añadir un tiempo de delay al Script
def delay(num):
    time.sleep(num)

#Bloque readme
def readmeGen():
     print(fr"""
                                                      █▀▄▄▄█▀                                    
                                                       █   █                                     
      ▀▄▄▄▄▄▄▄▀   ▄▀▀█▀▀█▀▄▄     ▄▀▀▒▀▀▄█▄▄▄▄▄         █ ░ █    ▀▄▄▄▄▄▄▄▀▄▄▄▄▄▄▀     ▄▀▀█▀▀█▀▄▄  
     ██▓██▀██▓█  █ ░▒█  ▒█▓█░   █ ░ █   ░█▓██      ▄▄▄ █░▒░█   ██▓██▀██▓██▒███▓██   █ ░▒█  ▒█▓█░ 
    █▓▒▓ ▌ ▐ ▓▒ █▒░▒░   ░▓▀▀▀  █░▒░█    █▓▒▓█   ▄▄▀▀▀▀▄█▒▓▒█  █▓▒▓ ▌ ▐ ▓▒▓█▌▐ ▓▒▓█ █▒░▒░   ░▓▀▀▀ 
    █▒░▒▓       █▒▓▒█▀■▀▀▀     █▒▓▒█    █▒░▒░  ░ ▒░█  ██▓█▓█  █▒░▒▓   ▓▒░▒█  ▓▒░▒█ █▒▓▒█▀■▀▀▀    
    █░ ░▓       █▓█▓░    ▄▄■▄  █▓█▓█    █░ ░▒  ▐░▓▒▌  ▐░█░██▌ █░ ░▓   ▓░ ░█  ▓░ ░█ █▓█▓░    ▄▄■▄ 
    ██ ░░        █ ░▒▄ ▄▒░░▒▓▌  █░▒░ ▄ ▄█ ░ ▓  ▓▓ ▓▓   ▒░▒░█▌ ██ ░░   ░░ ██  ░░ ██  █ ░▒▄ ▄▒░░▒▓▌
    ▄▄▀▄▄          ▀▄▄▄▄▀▀▀▀      ▀▀▀▀▀  ▀■▄█▄  ▄▀▀▀▀▄▄▄▀▀▀▀  ▄▄▀▄▄   ▄▄▀▄▄  ▄▄▀▄▄    ▀▄▄▄▄▀▀▀▀  
    
    
    - [Resposabilidad]                                                                  
    -
    - Eevilsaint no se hace responsable de cualquier uso indevido de este script
    - el motivo de su existencia es mero aburrimiento y ganas de mejorar el desarrollo
    - de malware controlado (en un entorno seguro y con permiso). 
    -
    - [Uso]
    -
    - Es algo muy simple, tienes un menu de opciones donde puedes seleccionar el tipo de ataque
    - que quieres realizar (Wifi, Bluetooth, etc...).
    - Según que opción selecciones tendras diferentes tipos de ataques como bluetooth spoofing
    - o ataques de denegacion de servicio, etc..
    -
    - [Proposito]
    -
    - Como he comentado anterormente el origen el es aburrimiento, pero un poco más adentro de mi ser
    - el objetivo real seria el aprender y ayudar a cuyo redteam quiera aprender o mejorar.
    """)


usuarioSeleccionado = []

#Seccion de Ataque por Bluetooth
def bloodthAttackMenu(atacanteSeleccionado):
            respValida = False
            tabla = []
            delay(0.5)
            while respValida != True:
                if usuarioSeleccionado == []:
                    print(fr"[No hay ningun objetivo seleccionado.]")
                else:
                    print(f"{usuarioSeleccionado[0]}")
                delay(1)
                print(fr"""
▀█▄▄▄▀█         ▄▄▄▀▀▀█                                    █▀▄▄▄█▀ ▄▄▄▀▀▀█    ▄▄▄▀▀▀█        
 █   █           █   █                                      █   █   █   █      █   █         
 █ ░ █           █ ░ █    ▀▄▄▄▄▄▄▄▀     ▀▄▄▄▄▄▄▄▀           █ ░ █   █ ░ █▄▄▄   █ ░ █         
 █░▒░█           █░▒░█   ██▓██▀██▓██   ██▓██▀██▓██      ▄▄▄ █░▒░█   █░▒░▀▓█▀▀  █░▒░█         
 █▒▓▒█░▀▀▀▀■▄    █▒▓▒█  █▓▒▓     ▓▒▓█ █▓▒▓     ▓▒▓█  ▄▄▀▀▀▀▄█▒▓▒█   █▒▓▒██░█   █▒▓▒▄▀▀▓▄▄▄■▄ 
 █▓█▓█   ░░▒ ░   █▓█▓░  █▒░▒▓   ▓▒░▒█ █▒░▒▓   ▓▒░▒█ ░ ▒░█  ██▓█▓█   █▓█▓░▒▀    █▓█▓░  ▐▐░▓█▌▌
 ██░█░   ▐▒▓░▌▌  █ ░ ▒  █░ ░▓   ▓░ ░█ █░ ░▓   ▓░ ░█ ▐░▓▒▌  ▐░█░██▌  █ ░ ▒░     █ ░ ▒   █▓▒▓█░
▄█░▒░▒   ▓▓ ▓▓   █░▒░▓   █ ░▒ ▄ ▒░ █   █ ░▒ ▄ ▒░ █  ▓▓ ▓▓   ▒░▒░█▌  █░▒░▓▓▄■▄  █░▒░▓   █▒░░▒▒
 ▀▀▀▀▄▄▄▀▀▀▀▄    █▀▀▀     ▀▄▄▄■▄▄▄▀     ▀▄▄▄■▄▄▄▀    ▄▀▀▀▀▄▄▄▀▀▀▀   ■▀▀▀▄▀▀▀▀  █▀▀▀    █░▄▄▄▓
                ▀▀                                                 ▀▀         ▀▀     ■▀▀▀    
                                   [Bluetooth Selected]

OPCIONES:

[1] Scan Devices
[2] Deauth Attack
[3] BlueSpoofing
[4] Massive Apple Attack
[5] Exit

""")
                respuestaBloodth = input("[?] Usuario: ")
                if int(respuestaBloodth) == 1:
                    segundosAnalisis = input("[?] Indica el tiempo del analisis BT: ")
                    respValida = False
                    if int(segundosAnalisis) >= 1:
                         asyncio.run(escaneandoBluetooth(tabla,int(segundosAnalisis),atacanteSeleccionado)) 
                    else:
                         print("[X] ¿Sabes como funciona el tiempo?... (NO SE PUEDEN PONER NUMEROS NEGATIVOS)")
                elif int(respuestaBloodth) == 2:
                     pro
                
                elif int(respuestaBloodth) == 5:
                    print("OK")
                    respValida=True
                else:
                    print("[X] Respuesta no valida.")


#Funcionalidad de escaneo de bluetooth
async def escaneandoBluetooth(tabla, timeOut, selected):
    delay(2)
    print("[*] Escaneando BT... ")

    identificador = 0
    devices = await BleakScanner.discover(
            timeout=timeOut,
            return_adv=True
        )
    
    for address, (d,adv) in devices.items():
        identificador = identificador +1
        nombre = adv.local_name 
        if nombre is not None:
            tabla.append([
                identificador,
                nombre,
                address,
                adv.rssi
            ])
    print(f"[+] Se han encontrado {len(tabla)} objetivos.")
    print(tabulate(
        tabla,
        headers=["ID","NOMBRE", "DIRECCION", "RSSI (dBm)"],
        tablefmt="grid"
    ))

    selected = input("[?]- Selecciona un objetivo: ")

    for objetivos in tabla:
        if objetivos[0] == int(selected):
            usuarioSeleccionado.append([objetivos[1],objetivos[2]])
            break
    subprocess.run("clear")
    



#https://foro.elhacker.net/hacking_mobile/herramientas_bluejacking_bluesnarfingetc-t211880.0.html