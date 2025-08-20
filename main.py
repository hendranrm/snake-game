from turtle import Turtle, Screen
import time

screen = Screen()
screen.title("Snake Game")
screen.screensize(canvwidth=600, canvheight=600)
screen.bgcolor("black")
screen.tracer(0)

turtle_1 = Turtle()
turtle_2 = Turtle()
turtle_3 = Turtle()
game_on = True

parts_of_snake = []
for each_part in range(0, 3):
    snake = Turtle()
    snake.color("white")
    snake.shape("square")
    snake.penup()
    parts_of_snake.append(snake)
    
snake_body = parts_of_snake[1]
snake_body.setx(-20)
snake_tail = parts_of_snake[2]
snake_tail.setx(-40)

while game_on:
    screen.update()
    time.sleep(0.1)
    for parts in range(len(parts_of_snake)-1, 0, -1):
        cor_x = parts_of_snake[parts - 1].xcor()
        cor_y = parts_of_snake[parts - 1].ycor()
        parts_of_snake[parts].goto(cor_x, cor_y)
    parts_of_snake[0].forward(20)
    parts_of_snake[0].left(90)
    
        
        
screen.exitonclick()