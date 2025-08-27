from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score_value = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()
                
    def update_scoreboard(self):
        self.goto(x=0, y=270)
        self.write(f"Score : {self.score_value}", "false", align='center', font=('Arial', 24, 'normal'))
        
    def increase_score(self):
        self.score_value += 1
        self.clear()
        self.update_scoreboard()
        
    def game_over(self):
        self.clear()
        self.goto(x=0, y=270)
        self.write(f"Game Over", "false", align='center', font=('Arial', 50, 'normal'))
        self.goto(x=0, y=0)
        self.write(f"Final Score : {self.score_value}", "false", align='center', font=('Arial', 24, 'normal'))