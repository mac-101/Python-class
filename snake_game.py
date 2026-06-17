import turtle
import random
import time

# creating the screen

screen = turtle.Screen()
screen.title("SNAKE GAME")
screen.setup(width=700,height=700)
screen.tracer(0)
screen.bgcolor("#1d1d1d")

turtle.speed(5)
turtle.pensize(4)
turtle.penup()
turtle.goto(-310, 250)
turtle.pendown()
turtle.color("red")
turtle.forward(600)
turtle.rigth(90)
turtle.forward(500)
turtle.rigth(90)
turtle.forward(600)
turtle.rigth(90)
turtle.forward(500)
turtle.penup(90)
turtle.hideturtle()


score = 0
delay = 0.1

snake = turtle.Turtle()
snake.speed()
snake.shape("square")
snake.color("green")
snake.penup()
snake.goto(0, 0)
snake.direction = 'stop'

fruit = turtle.Turtle()
fruit.speed(0)
fruit.shape("square")
fruit.color("white")
fruit.penup()
fruit.goto(30, 30)

old_fruit = []

scoring = turtle.Turtle()
scoring.speed(0)
scoring.color("white")
scoring.penup()
scoring.hideturtle()
scoring.goto(0, 300)
scoring.write("score: ", align="center", font=("Courier", 24, "bold"))

def snake_go_up():
    if snake.direction != "down":
        snake.direction = "up"
        
def snake_go_down():
    if snake.direction != "up":
        snake.direction = "down"
        
def snake_go_left():
    if snake.direction != "right":
        snake.direction = "left"
def snake_go_right():
    if snake.direction != "left":
        snake.direction = "right"
        
def move():
    if snake.direction == "up":
        y = snake.ycor()
        snake.sety(y + 20)
    if snake.direction == "down":
        y = snake.ycor()
        snake.sety(y - 20)
    if snake.direction == "left":
        x = snake.xcor()
        snake.setx(x + 20)
    if snake.direction == "right":
        x = snake.ycor()
        snake.setx(x - 20)
        
screen.listen()
screen.onkeypress(snake_go_up, "up")