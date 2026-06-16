from turtle import Turtle



class Revealer(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()


    def write_answer(self, x, y, answer):
        self.goto(x, y)
        self.write(answer, font=("Arial", 10, "bold"))

    def game_over(self, answer):
        self.goto(-100, 0)
        self.write(f"{answer} is not a state.\n     Game Over",
                   font=("Arial", 20, "bold"))

    def congrats(self):
        self.goto(-70, 0)
        self.write(f'You named all 50 states!\nCongrats you win!',
                   font=("Arial", 20, "bold"))


class Scoreboard(Turtle):
    answers = []
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(-75, 250)
        self.score = 0
        with open(r'data.txt', 'r') as f:
            self.highscore = int(f.read())
            f.close()
        self.write(f"Score: {self.score}    High Score: {self.highscore}",
                   font=("Arial", 10, "bold"))

    def write_score(self):
        self.score = len(self.answers)
        if self.score > self.highscore:
            self.highscore = self.score
            with open('data.txt', 'w') as f:
                f.write(str(self.highscore))
        self.write(f"Score: {self.score}    High Score: {self.highscore}",
                   font=("Arial", 10, "bold"))
