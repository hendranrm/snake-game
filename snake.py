from turtle import Turtle

# creating snake class with functional methods
class Snake:
    def __init__(self):
        self.parts_of_snake = []
        self.create_snake()
        self.set_position()
        
    def create_snake(self):
        for each_part in range(0, 3):
            snake = Turtle()
            snake.color("white")
            snake.shape("square")
            snake.penup()
            self.parts_of_snake.append(snake)

    def set_position(self):
        snake_body = self.parts_of_snake[1]
        snake_body.setx(-20)
        snake_tail = self.parts_of_snake[2]
        snake_tail.setx(-40)
    
    def move(self):        
        for parts in range(len(self.parts_of_snake)-1, 0, -1):
            cor_x = self.parts_of_snake[parts - 1].xcor()
            cor_y = self.parts_of_snake[parts - 1].ycor()
            self.parts_of_snake[parts].goto(cor_x, cor_y)
            
        self.parts_of_snake[0].forward(20)
    
    def move_up(self):
        if self.parts_of_snake[0].heading() != 270:
            self.parts_of_snake[0].setheading(90)
        
    def left(self):
        if self.parts_of_snake[0].heading() != 0:
            self.parts_of_snake[0].setheading(180)
        
    def right(self):
        if self.parts_of_snake[0].heading() != 180:
            self.parts_of_snake[0].setheading(0)
        
    def down(self):
        if self.parts_of_snake[0].heading() != 90:
            self.parts_of_snake[0].setheading(270)
        
    def add_length(self):
        snake = Turtle()
        snake.color("white")
        snake.shape("square")
        snake.penup()
        snake.goto(self.parts_of_snake[-1].position())
        self.parts_of_snake.append(snake)