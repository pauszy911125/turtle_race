
from turtle import Screen,Turtle
import random
screen=Screen()
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make your bet",prompt="Which turtle win the race? Enter a color:")

is_race=False
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

def position_y(index):
    n = len(colors)
    y_top = screen.window_height() / 2
    spacing = screen.window_height() / n
    return y_top - (index + 0.5) * spacing

def random_forward():
    return random.randrange(1,10)
timmies=[]
for i, color in enumerate(colors):
    timmy=Turtle(shape="turtle")
    timmy.penup()
    timmy.goto(-230, position_y(i))
    timmy.color(color)
    timmies.append(timmy)
print(timmies)
if user_bet:
    is_race=True


while is_race:
    for timmy in timmies:
        move_forward = random_forward()
        timmy.forward(move_forward)

        if timmy.xcor() >= 230:
            winning_color=timmy.color()
            timmy.goto(0, 0)
            if winning_color==user_bet:
                timmy.write(f"You won! The winner is {winning_color}",move=True, align="center", font=("Arial", 24, "bold"))
            else:
                timmy.write(f"You lost",move=True, align="center",font=("Arial", 24, "bold"))
            is_race = False
            break





# jaba_turtle=Turtle()
# def move_forwards():
#     jaba_turtle.forward(10)
#
# def move_backwards():
#     jaba_turtle.backward(10)
# screen.listen()
#
# def move_right():
#     new_headring=jaba_turtle.heading()-10
#     jaba_turtle.setheading(new_headring)
#
# def move_left():
#     new_headring = jaba_turtle.heading() + 10
#     jaba_turtle.setheading(new_headring)
#
# def clear():
#     jaba_turtle.home()
#     jaba_turtle.clear()
#
#
# screen.onkey(key="w",fun=move_forwards)
# screen.onkey(key="s",fun=move_backwards)
# screen.onkey(key="a",fun=move_left)
# screen.onkey(key="d",fun=move_right)
# screen.onkey(key="c",fun=clear)
screen.exitonclick()
