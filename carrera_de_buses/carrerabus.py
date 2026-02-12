import os
import time
import random

def buses(n1, n2):
    output = []

    # Línea superior (meta)
    output.append(" " * 115 + "🏁")
    output.append("")

    # BUS COCA COLA
    output.append((n1 * " ") + "      __________________")
    output.append((n1 * " ") + " ____/[] [] [] [] [] [] \\____")
    output.append((n1 * " ") + "|_      CHIVA COLA          _|")
    output.append((n1 * " ") + "   -O---------------------O-")
    output.append(115 * "_")

    # BUS PEPSI
    output.append((n2 * " ") + "      __________________")
    output.append((n2 * " ") + " ____/[] [] [] [] [] [] \\____")
    output.append((n2 * " ") + "|_         SPRITE            _|")
    output.append((n2 * " ") + "  -O---------------------O-")
    output.append(115 * "_")

    return "\n".join(output)


# Posiciones iniciales
a = 0
b = 0
gano = None

os.system("cls" if os.name == "nt" else "clear")

print("<<<<<<<<<<< CARRERA DE BUSES >>>>>>>>>>>")
print("         CHIVA COLA VS SPRITE")
time.sleep(2)

while a < 97 and b < 97:
    c = random.randint(1, 2)

    if c == 1:
        a += 1
    else:
        b += 1

    os.system("cls" if os.name == "nt" else "clear")
    print(buses(a, b))
    time.sleep(0.07)

if a >= 97:
    gano = "CHIVA COLA"
if b >= 97:
    gano = "SPRITE"

print(f"\n🏆 GANÓ LA CARRERA: {gano}")
