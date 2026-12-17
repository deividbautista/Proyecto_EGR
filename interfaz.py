import questionary
from rich.console import Console 
from rich.panel import Panel
from rich.theme import Theme
from rich.columns import Columns
import random
import time

tema_dracula = Theme ({
    "titulo": "bold #bd93f9",      # Púrpura suave
    "info": "#8be9fd",             # Cian claro
    "exito": "bold #50fa7b",       # Verde menta
    "alerta": "#ffb86c",           # Naranja pastel
    "error": "bold #ff5555",       # Rojo coral
    "sutil": "italic #6272a4"      # Gris azulado
})

console = Console(theme=tema_dracula)

def barra_de_vida(actual, maxima, longitud=20):
    relleno = round(longitud * actual / maxima)
    return "█" * relleno + "░" * (longitud - relleno)

def mostrar_ataques(ataques):
    # mostrar ataques en menu
    opciones = []
    for nombre, info in ataques.items():
        opciones.append(questionary.Choice(f"{nombre} : {info["tipo"]} : {info["cant"]}% / gasta {info["estamina"]} PES", value=nombre))

    respuesta = questionary.select("Usaste", choices=opciones).ask()
    return respuesta


def mostrar_estado_jugadores(jugador_1, jugador_2):
    jugador1 = Panel(f"[alerta]Entidad: {jugador_1.equipo[0].nombre}[/alerta]\n[info]PH: {barra_de_vida(jugador_1.equipo[0].salud, jugador_1.equipo[0].ph)}\nPES: {jugador_1.equipo[0].estamina}/{jugador_1.equipo[0].pes} [/info]", title=f"[titulo]{jugador_1.nombre_jugador}[/titulo]", border_style="sutil")
    jugador2 = Panel(f"[alerta]Entidad: {jugador_2.equipo[0].nombre}[/alerta]\n[info]PH: {barra_de_vida(jugador_2.equipo[0].salud, jugador_2.equipo[0].ph)}\nPES: {jugador_2.equipo[0].estamina}/{jugador_2.equipo[0].pes} [/info]", title=f"[titulo]{jugador_2.nombre_jugador}[/titulo]", border_style="sutil")

    console.print(Columns([jugador1, jugador2], equal=True))
    
def dibujar_pantalla(jugador_1, jugador_2, alertas):
    console.clear()
    mostrar_estado_jugadores(jugador_1, jugador_2)
    console.rule(alertas, align="left")
    print("")

def pantalla_completa():
    return console.screen(hide_cursor=False)

def pausa_activa():
    with console.status("[italic]Enemigo calculando...[/italic]"):
        time.sleep(random.uniform(1,3))