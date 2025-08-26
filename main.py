from turtle import Turtle, Screen
from snake import Snake
import time

screen = Screen()
screen.title("Snake Game")
screen.screensize(canvwidth=600, canvheight=600)
screen.bgcolor("black")
screen.tracer(0)

game_on = True

snake = Snake()

screen.listen()

screen.onkey(snake.move_up, "Up")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")

while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
screen.exitonclick()