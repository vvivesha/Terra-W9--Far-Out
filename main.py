import time
from time import sleep
one = "not picked"
two = "not picked"

def slow_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = "")
        sleep(delay)

print("Star Farm")
print("=========")
for gap in range(3):
    print(" ")
#print("=========")
speed_mode = input("Activate Speed Mode?  (y/n)  ")
if speed_mode == "y":
    secs = 0
if speed_mode == "n":
    secs = 0.05
slow_print("***Use this window to interact with the game. For extra visual pleasure, consider using a split-screen setup to see both this and the visual window!", secs)
print(" ")
print("***Visual window loading...")
for gap in range(5):
    print(" ")
print("--------------------")
print("-----background-----")
print("--------------------")
for gap in range(3):
    print(" ")
slow_print("In this universe, all kinds of things are possible.", secs)
print(" ")
print("but for you... you have to continue the family business. Yes, for the rest of your life.")
print(" ")
time.sleep(0.1)
slow_print("Dad: CHILD! GET BACK TO WORKKK!!  >:(", secs)
shade = "black"
screen_shade = "#C82909" #a red
print(" ")
print(" ")
slow_print("welp...", secs)
print(" ")
input("Press anything and then Enter to continue.")
import turtle
screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()  #text-turtle
s = turtle.Turtle()  #scene-turtle
p = turtle.Turtle()  #player-marker-turtle

t.hideturtle()
s.hideturtle()
p.showturtle()

def screen_presets():
    global screen_shade
    screen.bgcolor(screen_shade) #a red

def t_presets():
    global shade
    t.hideturtle()
    t.clear()
    t.color(shade) #starts as black
    screen.ontimer(t_clear, 3000)

def t_clear():
    t.clear()

def s_presets():
    global shade1
    s.hideturtle()
    s.clear()
    s.color("black", shade1)
    s.penup()

def p_presets():
    p.dot
    p.shapesize(stretch_wid = 0.5, stretch_len = 0.5, outline = 1)
    p.color("orange", "yellow")
    p.showturtle()
    p.penup()
    

def s_factory_load():
    global shade1
    shade1 = "gray"
    s_presets()
    s.shapesize(stretch_wid = 5, stretch_len = 5, outline = 1)
    s.stamp()


screen_presets()
t_presets()
t.write("Dad is angry. \nWhat do you do??", align = "center", font = ("Courier New", 20, "normal"))

def one_submissive():
    global one
    one = "submissive"
    screen.bgcolor("#D65238")
    t_presets()
    t.write("FACTORY", align = "center", font = ("Impact", 30, "normal"))
    s_factory_load()
    p_presets()

for gap in range(3):
    print(" ")
print("---")
print(" ")
slow_print("1)  Listen to Dad and go to the family's factory", secs)
print(" ")
slow_print("2)  Return to your room and ignore Dad", secs)
print(" ")
slow_print("3)  Yell back at Dad with attitude", secs)
print(" ")
print(" ")
one_choice = input("Answer with 1, 2, or 3.")
if one_choice == "1":
    print("You sigh to yourself before you adhere to your father's wishes once again. You are still in your sleepwear when you arrive at the Factory.")
    one_submissive()
