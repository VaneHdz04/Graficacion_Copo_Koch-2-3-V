import turtle

def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        koch_curve(t, length, level-1)
        t.left(60)
        koch_curve(t, length, level-1)
        t.right(120)
        koch_curve(t, length, level-1)
        t.left(60)
        koch_curve(t, length, level-1)

# --- Configuración ---
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.color("black")

# Posición inicial centrada
t.penup()
t.goto(-200, 100)
t.pendown()

nivel = 4      # nivel de recursión
longitud = 400 # tamaño del lado

# Dibujar la mitad del copo = dos lados consecutivos
koch_curve(t, longitud, nivel)
t.right(120)   # giro para formar ángulo correcto
koch_curve(t, longitud, nivel)

turtle.done()
