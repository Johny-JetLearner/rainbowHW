import pgzrun
WIDTH = 600
HEIGHT = 600
def draw():
    screen.draw.circle((300, 300), 140, "red")
    screen.draw.circle((300, 300), 120, "orange")
    screen.draw.circle((300, 300), 100, "yellow")
    screen.draw.circle((300, 300), 80, "green")
    screen.draw.circle((300, 300), 60, "blue")
    screen.draw.circle((300, 300), 40, "purple")
pgzrun.go()