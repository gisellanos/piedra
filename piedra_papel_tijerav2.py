
import random  

# Configuración
opciones = ["piedra", "papel", "tijera"]  
rondas_totales = 5  # Ejemplo: mejor de 5
victorias_necesarias = 3

print("¡Bienvenido! Vamos a jugar a Piedra, Papel o Tijera.") 
print(f"Partida: mejor de {rondas_totales} (primero en llegar a {victorias_necesarias} gana)")  

# Inicialización
ronda = 1 
puntos_usuario = 0 
puntos_pc = 0 

# Función auxiliar para verificar si el juego puede continuar
def se_puede_seguir(ronda, puntos_usuario, puntos_pc):
    rondas_restantes = rondas_totales - (ronda - 1)
    usuario_puede = puntos_usuario + rondas_restantes >= victorias_necesarias
    pc_puede = puntos_pc + rondas_restantes >= victorias_necesarias

    return (
        ronda <= rondas_totales and
        puntos_usuario < victorias_necesarias and
        puntos_pc < victorias_necesarias and
        usuario_puede and
        pc_puede
    )

# Juego
while se_puede_seguir(ronda, puntos_usuario, puntos_pc):
    print(f"\nRonda {ronda}")     
    jugada_usuario = input("Tu jugada (piedra/papel/tijera): ").strip().lower()      

    # Validación de jugada
    if jugada_usuario not in opciones:         
        print("Entrada no válida. Debe ser piedra, papel o tijera.") 
        continue  # no cuenta la ronda si la entrada es inválida      

    # Jugada de la computadora
    jugada_pc = random.choice(opciones)     
    print(f"La computadora eligió: {jugada_pc}")

    # Resultado de la ronda
    if jugada_usuario == jugada_pc:
        print("Empate.")  
    elif ((jugada_usuario == "piedra" and jugada_pc == "tijera") or
          (jugada_usuario == "papel" and jugada_pc == "piedra") or
          (jugada_usuario == "tijera" and jugada_pc == "papel")):         
        print("¡Ganaste la ronda!")         
        puntos_usuario += 1     
    else:         
        print("Perdiste la ronda.")        
        puntos_pc += 1      

    print(f"Puntuación: Usuario {puntos_usuario} - PC {puntos_pc}")  
    ronda += 1  

# Resultado final
print("\n=== Resultado final ===") 
print(f"Tus puntos: {puntos_usuario} | Puntos de la PC: {puntos_pc}")  

if puntos_usuario >= victorias_necesarias:
    print("¡Ganaste el juego! 🎉") 
elif puntos_pc >= victorias_necesarias:
    print("La computadora ganó el juego.") 
elif puntos_usuario > puntos_pc:     
    print("¡Ganaste el juego por puntos! 🎉") 
elif puntos_usuario < puntos_pc:     
    print("La computadora ganó el juego por puntos.") 
else:     
    print("Empate total.")
