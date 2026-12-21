import random
import time
from time import sleep
dad_mad = False
fact_time = False
one = "not picked"
two = "not picked"
came_from_fps = False
shove_active = False
instant_trace = True
working_done = True #???
work = 0
st_size = 3
awaiting_next = True
dad_text_done = False
screen_shade = "black"
shade = "yellow"
secs = 0

import turtle
screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()  #text-turtle
s = turtle.Turtle()  #scene-turtle
p = turtle.Turtle()  #player-marker-turtle
st = turtle.Turtle()  #star-turtle
f = turtle.Turtle()  #fact-turtle
d = turtle.Turtle()  #dad-turtle

f.hideturtle()
t.hideturtle()
s.hideturtle()
p.showturtle()
st.hideturtle()  #for now
d.hideturtle()

screen.tracer(0)

def screen_presets():
    global screen_shade
    screen.bgcolor(screen_shade) #a red
    screen.update()

def t_presets():
    global shade
    global fact_time
    t.hideturtle()
    t.clear()
    t.penup()
    if fact_time == True:
        t.goto(0, 150)
    else:
        t.goto(0, 0)
    t.color(shade) #starts as black
    # if fact_time == False:
    #     screen.ontimer(f_clear, 3000)
    screen.update()

def f_clear():  #every time u directly call upon this function, put cme_from_fps = False
    global fact_time
    global came_from_fps
    if fact_time == False:
        f.clear()
    if fact_time == True:
        p.hideturtle()
    screen.update()
    if came_from_fps == True:
        screen.ontimer(fps, 1000)
    else:
        return

def fps():
    global came_from_fps
    global instant_trace
    came_from_fps = True
    screen.ontimer(f_clear, 3000)
    if instant_trace == True:
        screen.update()
    #screen.ontimer(1000)

fps()

def t_clear():
    t.clear()
    screen.update()

def s_presets():
    global shade1
    global dad_mad
    s.hideturtle()
    s.clear()
    s.shape("square")
    s.shapesize(stretch_wid = 10, stretch_len = 10, outline = 1)
    if dad_mad == True:
        s.color("red", shade1)
    if dad_mad == False:
        s.color(shade1, shade1)
    s.penup()
    s.stamp()
    screen.update()

def p_presets():
    p.shape("circle")
    p.shapesize(stretch_wid = 0.5, stretch_len = 0.5, outline = 1)
    p.color("orange", "yellow")
    p.showturtle()
    p.penup()
    screen.update()

def d_presets():
    global dad_mad
    d.hideturtle
    d.penup()
    d.shape("circle")
    d.shapesize(stretch_wid = 0.8, stretch_len = 0.9, outline = 1)
    if dad_mad == True:
        d.color("gray", "red")
    if dad_mad == False:
        d.color("gray", "green")
    screen.update()

def fact_presets():
    global shade
    global fact_time
    fact_time = True
    f.penup()
    f.goto(0, 0)
    f.clear()
    f.hideturtle()
    f.shape("circle")
    f.shapesize(stretch_wid = 10, stretch_len = 10, outline = 1)
    f.color("white", "#70634B")
    f.stamp()
    shade = "white"  #font color of the fact-text
    f.seth(0)
    f.right(90)
    f.forward(50)
    screen.update()
    return

def dad_text():
    global awaiting_next
    global dad_text_done
    dad_text_done = True
    if awaiting_next == False:
        return
    else:
        d.clear()
        d.color("red", "red")
        d.write("[with scorn in voice] \n...just be faster, next time.", align = "left", font = ("Courier New", 10, "italic"))
        return

def dad_impressed():
    global work
    global awaiting_next
    global dad_text_done
    if dad_text_done == True:
        return
    if work >= 20:
        d_presets()
        d.speed(1)
        d.showturtle()
        d.goto(p.pos())
        if d.distance(p) < 2:
            d.backward(3)
        d.pencolor("white")
        d.write("Hey, son. I'm sorry about earlier. \n Your work is impressive.", align = "left", font = ("Courier New", 10, "normal"))
        if awaiting_next == True:
            dad_text()
            return
        if awaiting_next == False:
            screen.ontimer(dad_impressed, 1000)
        d_presets()
        return

def bg_flash():
    global st_size
    values1 = range(1, 5)
    values2 = range(6, 15)
    for flashing in range(3):
        if st_size in values1:
            screen.bgcolor("white")
            screen.update()
            screen.bgcolor("#06032B")
            screen.update()
            return
        if st_size in values2:
            screen.bgcolor("#A39BA8")
            screen.update()
            screen.bgcolor("#06032B")
            screen.update()

def st_presets():
    global st_size
    global work
    global dad_text_done
    if dad_text_done == True:
        return
    if work >= 20:
        dad_impressed()
        return
    st.clear()
    work += 1
    if work == 5:
        st_size += 1
    if work == 8:
        st_size += 1
    if work == 10:
        st_size += 1
    if work == 15:
        st_size += 2
    if work > 20:
        st_size += 3
    #for repeats in range(5): #bc 360 degrees / 5 = 72 degrees
    st.clear()
    st.penup()
    st.hideturtle()
    st.shape("triangle")
    st.setheading(0)
    st.shapesize(stretch_wid = int(st_size), stretch_len = int(st_size))
    st.color("white", "yellow")
    st.stamp()
    for repeats in range(5):
        st.right(72)
        st.stamp()
        screen.update()
        bg_flash()
        screen.update()

def p_working_anim():
    global instant_trace
    global working_done
    global work
    if p.distance(st) < 100 and work >= 10:
        p.backward(70)
    for working in range(3):
        instant_trace = False
        screen.tracer(1)
        p.speed(1)
        p.backward(2)
        p.left(1)
        p.forward(1)
        p.right(1)
        p.forward(1)
    if working_done == True:
        return
    else:
        screen.ontimer(building_star, 3000)

def building_star():
    global working_done
    global work
    global dad_text_done
    f.clear()
    working_done = False
    fps()
    p_presets()
    st_presets()
    if dad_text_done == True:
        return
    p_working_anim()
    p.pencolor("white")
    if work == 1:
        p.clear()
        p.write("builidng star", align = "center", font = ("Courier New", 10, "normal"))
    bg_flash()
    p_presets()
    p.showturtle()
    if work <= 3:
        p.goto(st.pos())
    if p.distance(st) < 20:
        p.backward(45)
        p_working_anim()

#def star():

def s_factory_load():
    global shade1
    global dad_mad
    shade1 = "#363232"
    s_presets()
    s.shapesize(stretch_wid = 5, stretch_len = 5, outline = 1)  #border for if dad_mad == True
    s.stamp()
    screen.update()

screen_presets()
t_presets()
t.write("Dad is angry. \nWhat do you do??", align = "center", font = ("Courier New", 20, "normal"))
screen.update()

def one_1_fact():
    global fact_time
    fact_time = True
    f.clear()
    fact_presets()
    f.write("According to Sandra Knispel's \n2025 article on rochester.edu, \n(105 Israeli participating) \nteens were found to \nheed warnings more when \nparents modeled values and \nshowed understanding.", align = "center", font = ("Verdana", 8, "normal"))
    screen.update()
    #time.sleep(5)

def two_1_fact():
    global fact_time
    fact_time = True
    f.clear()
    fact_presets()
    #f.goto(0, -50)
    f.write("A 2026 article by the \nWorld Health Organization \nsays that parents/caregivers\n that were \"maltreated \nthemselves as a child\" \nhave an increased chance \nto take part in child \nmaltreatment.", align = "center", font = ("Verdana", 8, "normal"))
    screen.update()

def one_3_fact():
    global fact_time
    fact_time = True
    f.clear()
    fact_presets()
    f.write("From an article by Yshai \nBoussi, posted on \nportlandfamilycounseling.com, \nteens may not open up to their \nparents in case that \nthey add to their stress.", align = "center", font = ("Verdana", 8, "normal"))
    screen.update()

def two_fact():
    global fact_time
    fact_time = True
    f.clear()
    fact_presets()
    f.write("In 2024, Tyler Woods \nposted an article on \npsychologytoday.com, \nmentioning a study's findings: \n26 percent of young adults \nare estranged from their \nfathers and 6 percent \nare estranged\n from their mothers.", align = "center", font = ("Verdana", 9, "normal"))
    screen.update()

def three_2_fact():
    global fact_time
    fact_time = True
    f.clear()
    fact_presets()
    f.write("An article found on \npositivepsychology.com \nthat was written by \nAnna Katharina Schaffner, \nPhD, says that \"Meta Analyses \nhave revealed that the \nglobal prevalence of childhood \nemotional neglect is around 18% \n(Stoltenborgh et al., \n2013; Stoltenborgh et al., \n2015)\"", align = "center", font = ("Verdana", 8, "normal"))
    screen.update()

def one_submissive():
    global dad_mad
    global one
    one = "submissive"
    #screen.bgcolor("#D65238")
    t_presets()
    t.write("FACTORY", align = "center", font = ("Impact", 30, "normal"))
    s_factory_load()
    p_presets()
    screen.update()

def bedroom_load():
    global shade1
    shade1 = "black"
    s_presets()
    s.color("black", "black")  #nighttime; child wanted to stay asleep and wake up later or smth
    s.shapesize(stretch_wid = 10, stretch_len = 10, outline = 1)
    s.stamp()
    s_presets()
    screen.update()

def one_unbothered():
    global dad_mad
    global one
    one = "unbothered"
    t_presets()
    t.write("YOUR ROOM", align = "center", font = ("Impact", 30, "normal"))
    bedroom_load()
    p.hideturtle
    p.shape("square")  #temporary; for bed.
    p.shapesize(stretch_wid = 1, stretch_len = 2, outline = 1)
    p.color("white", "green")
    p.stamp()
    p_presets()
    screen.update()

def one_cantankerous():
    global dad_mad
    global one
    one = "cantankerous"
    t_presets()
    t.write("BASEMENT", align = "center", font = ("Impact", 30, "normal"))
    p_presets()
    screen.update()

def shoved_effect_up():
    global shove_active
    if shove_active == True:
        p.penup()
        p.color("orange", "yellow")
        shove_active = False
        screen.ontimer(shoved_effect_down, 300)

def shoved_effect_down():
    global shove_active
    if shove_active == True:
        p.color("white", "gray")
        p.pendown()
        p.color("orange", "red")
        screen.ontimer(shoved_effect_up, 300) 
    else:
        p.penup()
        p.color("orange", "yellow")
        #return 

def dad_shove():
    global shove_active
    global instant_trace
    shove_active = False
    screen.update()
    instant_trace = False
    screen.tracer(1)
    p.showturtle()
    d_presets()
    d.showturtle()
    time.sleep(1)
    d.speed(1)
    #d.goto(p)
    d.goto(p.pos())
    if d.distance(p) < 0.7:
        d.speed(0.5)
        d.backward(5)
        p.speed(0.7)
        p.forward(20)
        screen.ontimer(shoved_effect_down, 300)
        d.backward(1)
        p.right(3)
        p.forward(2)
        p.left(1)
        d.right(3)
        d.speed(1)
        d.forward(2)
        p.forward(5)
        p.speed(1)
        shove_active = False
        screen.tracer(0)
        instant_trace = True
        screen.update()

def one1_hallway():
    global dad_mad
    d_presets()
    p_presets()
    d.goto(0, -100)
    d.showturtle()
    dad_shove()
    p.color("orange", "red")
    screen.update()
    screen.bgcolor("#A3333D")
    return

def numeral_stuff():
    global spot_x
    global spot_y
    global number_set
    global speeds
    global spot_x_range
    global spot_y_range
    number_set = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1]
    spot_x_range = range(-50, 50)
    spot_y_range = range(-60, 60)


def player_frantic_anim():
    global instant_trace
    global spot_x
    global spot_y
    global speeds
    global number_set
    global spot_x_range
    global spot_y_range
    numeral_stuff()
    p_presets()
    instant_trace = False
    screen.tracer(1)
    speeds = random.choice(number_set)
    p.speed(0.8)
    p.color("#A33B20", "#F64740")
    spot_x = random.randint(spot_x_range)
    spot_y = random.randint(spot_y_range)
    p.goto(spot_x, spot_y)

def restart2():
    global dad_mad
    global fact_time
    global one
    global two
    global came_from_fps
    global shove_active
    global instant_trace
    global working_dong
    global work
    global st_size
    global awaiting_next
    global dad_text_done
    dad_mad = False
    fact_time = False
    one = "not picked"
    two = "not picked"
    came_from_fps = False
    shove_active = False
    instant_trace = True
    working_done = True #???
    work = 0
    st_size = 3
    awaiting_next = True
    dad_text_done = False

def slow_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = "")
        sleep(delay)

def restart3():
    fps()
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
        dad_mad = False
        print("You sigh to yourself before you adhere to your father's wishes once again. You are still in your sleepwear when you arrive at the Factory.")
        one_submissive()
        one_1_fact()
        print(" ")
        input("Press Enter to continue.")
        print(" ")
        slow_print("...but is Dad listening to you?", secs)
        print(" ")
        print("1)  Yeah, he for sure is! He's just not a morning person.")
        print("2)  No... but I'll still finish my work here and then talk to him about it.")
        two_choice = input("What do you think?  (1 or 2)  ")
        if two_choice == "2":
            fact_time = False
            slow_print("YOU:  This feels off... but everyone deserves a second chance.", secs)
            print(" ")
            for gap in range(3):
                print(" ")
            print("========")
            print("LATER...")
            print("========")
            print(" ")
            slow_print("DAD [in a hushed tone]:  Hey son, sorry about the yelling, early this morning.", secs)
            print(" ")
            print("You feel some of the weight be lifted off of your chest as relief washes over you.")
            print(" ")
            slow_print("YOU [also in a hushed tone]:  Dad, why did you yell at me?", secs)
            print(" ")
            slow_print("DAD [in a guarded voice]:  Personal matters. Tomorrow, get up a half-hour earlier. If I find you still snoozing like the sun, you\'re sleeping in the backyard, for the next night.", secs)
            print(" ")
            slow_print("YOU [in a normal voice-volume]:  But, Dad... that's a bit extreme...", secs)
            print(" ")
            print("Dad's phone starts ringing. Mom is calling him from her house")
            print("Mom and Dad have been divorced since 2 weeks ago. Ever since Dad won custody over me, I haven't even seen Mom's face.")
            print(" ")
            slow_print("MOM [from Dad's phone]:  ... [static noises are heard] ... Hello??", secs)
            print(" ")
            slow_print("DAD:  Yes?", secs)
            print(" ")
            slow_print("MOM [desperate]:  I know that... [you cannot hear part of what she's telling Dad] ... but please ... can I just have my child back?", secs)
            print(" ")
            print("Oh. It\'s about me...")
            slow_print("YOU:  Mom...?", secs)
            print(" ")
            slow_print("MOM [shocked]:  My child!! Come to me, I\'ll take care of you! I love-", secs)
            print(" ")
            print("Dad hung up the phone on Mom. He looks both annoyed and angry.")
            print("You begin to think that Dad is a bit intimidating")
            fact_time = True
            two_1_fact()
            for gap in range(3):
                print(" ")
            input("Press Enter to continue.")
            fact_time = False
            print(" ")
            slow_print("DAD [angry]:  YOU. Do not speak to that woman ever again.", secs)
            print(" ")
            slow_print("YOU:  But-", secs)
            print(" ")
            slow_print("DAD [fuming and yelling]:  I SAID. Do NOT!!", secs)
            one1_hallway()
            print(" ")
            slow_print("You are hurt.", 0.1)
            print(" ")
            print("1)  Ask your big cousins for help")
            print("2)  Run to your Bedroom.")
            three_choice = input("What should you do?  (1 or 2)  ")
            if three_choice == "1":
                for gap in range(3):
                    print(" ")
                print("I'll ask my cousins for help.")
                print("You walk over to your cousins' room. Their doors are cracked open.")
                print(" ")
                slow_print("COUSIN 1 [speaking quietly to COUSIN 2]:  I don't know, I kinda feel bad about this.", secs)
                print(" ")
                slow_print("COUSIN 2 [firmly but quietly]:  It\'s either this situation or living with our father. At least you have a proper bed, now.", secs)
                print(" ")
                print("You\'ve heard enough. It sounds like your cousins are too fearful of Uncle's household to risk standing up for you.")
                print("You silently retreat from their doorway to return to your Bedroom.")
                bedroom_load()
                print("Another day. Could tomorrow be any worse?")
                if one == "unbothered":
                    commentary = "The sun will encourage you to persevere, no?"
                if one == "cantankerous":
                    commentary = "I guess that anger won, just this once :0"
                if one == "submissive":
                    commentary = "You live to see another day. Yayayay!"
                print(" ")
                slow_print("You discovered the happy ending!!!!!!!!", secs)
                print(" ")
                print("Before you go: You were " + one + ". " + commentary + " (You\'ve reached the end of this pathway!)")
                replay = input("Stick around to discovered more endings? Press 1 then Enter to replay!  ")
                if replay == "1":
                    restart1()
        if two_choice == "1":
            fact_time = False
            slow_print("YOU:  We all have bad days.", secs)
            print(" ")
            print("I'll just finish my work here.")
            print("As you work at Dad's Star Factory, you eventually make a star so great that you never would've thought that you could've made such a thing.")
            building_star()
            if awaiting_next == False:
                print("But do you believe him?")
                print("1)  Nod along and say nothing")
                print("2)  Tune him out")
                three_choice = input("What will you do?  (1 or 2)  ")
                if three_choice == "1":
                    print("You nod along, say nothing, and allow him to eventually leave you alone.")
                    bedroom_load()
                    print("As you head back to your Bedroom, you wonder: ")
                    fact_time = True
                    one_3_fact()
                if three_choice == "2":
                    print("You ignore him. It feels nice.")
                    print(" ")
                    slow_print("DAD [confused]:  CHILD. Did you hear me at all??", secs)
                    print(" ")
                    for gap in range(5):
                        print("***This is not advice for a relationship. This is only part of the story and the game. I am not responsible for issues outside of the mechanics/quality of the game. Please contact a professional; I am not a professional. Thank you!")
                        print(" ")
                        slow_print("Congratulations, you have become like many other teens that have learned to ignore their parents.", secs)
                        print(" ")
                        slow_print("Though it is neither ideal nor a characteristic of a healthy relationship, sometimes the relationship reaches this stage once one or both sides fail to satisfy the other.", secs)
                        print(" ")
                        print("You completed the Ignorer 2 Ending! Play again?")
                        if one == "submissive":
                            commentary = "You opted for a peaceful outcome. Did you find it peaceful?"
                        if one == "unbothered":
                            commentary = "Dad won't allow you to ignore him much longer... replay to find out what happens next!"
                        if one == "cantankerous":
                            commentary = "You definetely responded to sparks with your own fire."
                        for gap in range(3):
                            print(" ")
                        print(" ")
                        slow_print("How did you do? You chose to be " + one + ". " + commentary, secs)
                        print(" ")
                        for gap in range(3):
                            print(" ")
                        replay = input("Press 1 to play again; to exit the game, close out these two game-windows.")
                        if replay == "1":
                            restart1()
    if one_choice == "2":
        dad_mad = True
        print("You say nothing, roll over in your bed, and fall asleep to the sounds of your galactic backyard.")
        one_unbothered()
        print("As you continue to lay on your bed, you begin to feel a tad guilty for ignoring Dad.")
        print(" ")
        slow_print("YOU [in your head]:  Well, he would've ignored me or my feelings. So it's only fair.", secs)
        two_fact()
        print(" ")
        input("Press Enter to continue.")
        for gap in range(5):
            print(" ")
        if one == "submissive":
            commentary = "You did your best to keep Dad\'s emotions away from the danger zone."
        if one == "cantankerous":
            commentary = "You didn't appreciate Dad\'s attitude. So, you gave him some of what\'s in YOUR head. Another father would be likely to agree with your decision."
        if one == "unbothered":
            commentary = "After a while of this kind of treatment, ignoring the source of unhappy feelings and stress can certainly feel alluring."
        slow_print("Summary of your choices: You chose to be " + one + ". " + commentary, secs)
        slow_print("You've reached the end of this pathway. Play again? (Press 1, then press Enter. To leave, exit these 2 game-windows.)", secs)
        print(" ")
        replay = input("Leave or discover more endings?  ")
        if replay == "1":
            screen.clear()
            restart1()
    if one_choice == "3":
        dad_mad = True
        print("YOU: NO, I WON'T OKAY??? LET ME SLEEP.")
        print(" ")
        slow_print("DAD: CHILD, COME HERE RIGHT NOW. NOW!!", secs)
        print(" ")
        print(" ")
        print("YOU: NO!!")
        print(" ")
        slow_print("DAD: JEREMY AND NICO! Toss that one into the detention ward.", secs)
        print(" ")
        print(" ")
        print("Your own cousins will not listen to you. They're much older than you are, so they're both bigger and stronger. You struggled in vain, but were ultimately still tossed into the Basement, seething after spitting out insults at Dad.")
        one_cantankerous()
        print("You\'re stuck in the basement, now. You have two options:")
        print("1)  Find something to free yourself with.")
        print("2)  Scream for help and apologize profusely")
        two_choice = input("What do you do, now?  (1 or 2)  ")
        if two_choice == "1":
            print("")
        if two_choice == "2":
            print(" ")
            slow_print("YOU [desperately]:  I\'M SO SORRY, PLEASE LET ME OUT!!", secs)
            print(" ")
            player_frantic_anim()
            print("You scream and scream.")
            player_frantic_anim()
            print(" ")
            slow_print("But nobody seems to hear...", secs)
            print(" ")
            print("Abandonment is painful.")
            fact_time = True
            three_2_fact()
            input("Press Enter to continue.")
            if one == "cantankerous":
                commentary = "Careful, though. If Dad was angrier, you would've been in more trouble..."
            if one == "unbothered":
                commentary = "It won\'t work every time. You get to interpret if it worked out, this time."
            if one == "submissive":
                commentary = "That was a sad ending. How about you retry?"
            print("Your summary: You played as a " + one + "player. " + commentary)
            print("The End!")
            replay = input("Would you like to replay? Press 1 and then Enter, if yes! Otherwise, simply exit out of these two game-windows.")
            if replay == "1":
                restart1()


def next_restart_part():
    screen.bgcolor("black")
    screen.tracer(0)
    screen_presets()
    t_presets()
    t.write("Dad is angry. \nWhat do you do??", align = "center", font = ("Courier New", 20, "normal"))
    screen.update()
    restart3()

def restart1():
    global dad_mad
    global speed_mode
    global shade
    global screen_shade
    global secs
    screen.clear()
    restart2()
    print("Far off")
    print("=======")
    for gap in range(3):
        print(" ")
    #print("=======")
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
    shade = "yellow"
    #screen_shade = "#C82909" #a red
    screen_shade = "#06032B"  #a navy
    print(" ")
    print(" ")
    slow_print("welp...", secs)
    print(" ")
    input("Press anything and then Enter to continue.")
    next_restart_part()



restart1()


    
#restart3()



screen.mainloop()