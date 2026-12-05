
import subprocess
from tabulate import tabulate
from bleak import BleakScanner
from functionality import readmeGen
from functionality import bloodthAttackMenu

mainImg = fr"""
==================================================================================================================
                              ▄▄░▀▀▄ ▄▄▄▀▀▀█                                 ▄▄░▀▀▄               ▄▄▄▀▀▀█   
                              █  ▓█   █   █                                  █  ▓█                 █   █    
  ▄▀▀█▀▀█▀▄▄     ▀▄▄▄ ▄▄▄▀    █░░▀█   █ ░ █    ▄▀▀█▀▀█▀▄▄     ▄▀▀▒▀▀▄█▄▄▄▄▄  █░░▀█    ▀▄▄▄▄▄▄▄▀    █ ░ █▄▄▄ 
 █ ░▒█  ▒█▓█░   ██▓██ ██▓██    ▀▀▀    █░▒░█   █ ░▒█  ▒█▓█░   █ ░ █   ░█▓██    ▀▀▀    ██▓██▀██▓██   █░▒░▀▓█▀▀
█▒░▒░   ░▓▀▀▀  █▓▒▓     ▓▒▓█ ▀█▒▓▒█▀  █▒▓▒█  █▒░▒░░  ▀░▀▀▀  █░▒░█    █▓▒▓█  ▀█▒▓▒█▀ █▓▒▓     ▓▒▓█  █▒▓▒██░█ 
█▒▓▒█▀■▀▀▀     █▒░▒▓   ▓▒░▒█  █▓█▓░   █▓█▓░    ▀▀▀▀▀▄▄▄▄▄   █▒▓▒█    █▒░▒░   █▓█▓░  █▒░▒▓   ▓▒░▒█  █▓█▓░▒▀  
█▓█▓░    ▄▄■▄  ▐░ ░░   ░░ ░▌  █ ░ ▒   █ ░ ▒   ▄▄▄▄▄  ▐░▓█▓█ █▓█▓█    █░ ░▒   █ ░ ▒  █░ ░▓   ▓░ ░█  █ ░ ▒░   
 █ ░▒▄ ▄▒░░▒▓▌  ▀■░▒▄ ▄▒░■▀   █░▒░▓   █░▒░▓  ▐▓▒░░▒▄ ▄▒░ █▀  █░▒░ ▄ ▄█ ░ ▓   █░▒░▓  ██ ░░   ░░ ██  █░▒░▓▓▄■▄
   ▀▄▄▄▄▀▀▀▀       ▀▀▀▀▀     ▄█■▀▀ ▄  █▀▀▀     ▀▀▀▀▄▄▄▄▀       ▀▀▀▀▀  ▀■▄█▄ ▄█■▀▀ ▄ ▄▄▀▄▄   ▄▄▀▄▄  ■▀▀▀▄▀▀▀▀
                                     ▀▀                                                           ▀▀         

                                                [Th3Gh0stF4c3]

==================================================================================================================
                             𝕹 𝖔 𝖊𝖝𝖎𝖘𝖙𝖊 𝖑𝖆 𝖈𝖆𝖘𝖚𝖆𝖑𝖎𝖉𝖆𝖉 𝖘𝖔𝖑𝖔 𝖑𝖆 𝖈𝖆𝖚𝖘𝖆𝖑𝖎𝖉𝖆𝖉. – 𝕸𝖊𝖗𝖔𝖛𝖎𝖓𝖌𝖎𝖔
"""


def cleanterminal():
    subprocess.run("clear")

def mainScript():
    print(mainImg)
    print("""
[Selecciona una opción]:

(1)- Bluetooth.
(2)- Wifi. 
(3)- Readme.
(0)- Salir.
""")
    opcionUsuario = input("[?] Opcion: ")
    if (opcionUsuario == "1"):
        atacanteSeleccionado = None
        cleanterminal()
        bloodthAttackMenu(atacanteSeleccionado)
    elif (opcionUsuario == "2"):
        cleanterminal()
        print("Proximamente")
    elif (opcionUsuario == "3"):
        cleanterminal()
        readmeGen()
    elif (opcionUsuario == "4"):
        cleanterminal()
        print("[-] Saliendo del programa...")
    else: 
        print("[X] No es valida.")

mainScript()