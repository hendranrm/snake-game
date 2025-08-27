from turtle import Turtle, Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()
screen.title("Snake Game")
screen.screensize(canvwidth=600, canvheight=600)
screen.bgcolor("black")
screen.tracer(0)

game_on = True

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(snake.move_up, "Up")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")

while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    if snake.parts_of_snake[0].distance(food) < 15:
        food.refresh()
        scoreboard.increase_score()
        snake.add_length()
    
    if snake.parts_of_snake[0].xcor() > 480 or snake.parts_of_snake[0].xcor() < -480 or snake.parts_of_snake[0].ycor() > 580 or snake.parts_of_snake[0].ycor() < -580:
        game_on=False
        scoreboard.game_over()
        
    for segments in snake.parts_of_snake:
        
        if snake.parts_of_snake[0] == segments:
            pass
        elif snake.parts_of_snake[0].distance(segments) < 10:
            game_on = False
            scoreboard.game_over()
    
screen.exitonclick()