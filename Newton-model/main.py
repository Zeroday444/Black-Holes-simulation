from tkinter import *
from math import sqrt

"""
Modele Newtonien 
Formule simple:
F = (G*M*m)/(r²)
"""

m_soleil = 1000 # kg
m_terre = 5 # kg

x_terre = 475
y_terre = 200
x_soleil = 475
y_soleil = 325
x_mars = 475
y_mars = 100

vx_terre = 2.5
vy_terre = 0
vx_mars = 2
vy_mars = 0

dt = 0.1

G = 1 # m^3 kg^-1 s^-2

def acceleration(xs, ys, xp, yp):
    dx = xs - xp
    dy = ys - yp
    r = sqrt(dx**2 + dy**2)

    a = (G * m_soleil) / (r**2)

    ax = a * dx / r
    ay = a * dy / r

    return ax, ay

def position(x, y, vx, vy):
    global x_soleil, y_soleil

    ax, ay = acceleration(x_soleil, y_soleil, x, y)
    
    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

    return x, y, vx, vy

def dessiner(x, y, color, radius, tags=None):
    canvas.create_oval(x,y,x+radius,y+radius, fill=color, tags=tags)

def changer_vitesse(val):
    global dt
    dt = float(val)

def interface():
    global fenetre, canvas
    fenetre = Tk()
    fenetre.title("Modèle Newtonien")
    canvas = Canvas(
        fenetre, 
        width=1000, 
        height=700,
        bg="black"
        )
    canvas.pack()

    curseur = Scale(
        fenetre,
        from_=0.05,
        to=2,
        resolution=0.01,
        orient=HORIZONTAL,
        label="Vitesse de la simulation",
        command=changer_vitesse
    )

    curseur.set(0.1)
    curseur.pack()

    fenetre.after(10, maj)

def maj():
    global x_terre, y_terre, vx_terre, vy_terre
    global x_mars, y_mars, vx_mars, vy_mars


    # Earth
    x_terre, y_terre, vx_terre, vy_terre = position(
        x_terre, y_terre, vx_terre, vy_terre
        )

    # Mars
    x_mars, y_mars, vx_mars, vy_mars = position(
        x_mars, y_mars, vx_mars, vy_mars
        )

    canvas.delete("all")
    dessiner(x_soleil-25, y_soleil-25, "yellow", 50)
    dessiner(x_terre-10, y_terre-10, "blue", 20, tags="planete")
    dessiner(x_mars-9, y_mars-9, "red", 18, tags="planete")
    
    fenetre.after(10, maj)

interface()
fenetre.mainloop()