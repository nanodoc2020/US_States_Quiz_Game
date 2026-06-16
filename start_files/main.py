import pandas as pd
from vannah import Revealer, Scoreboard
import time, random, turtle



screen = turtle.Screen()
screen.title("U.S. States Game by E. Erik Larsen")
screen.setup(width=800, height=550)

img = "blank_states_img.gif"
screen.addshape(img)
turtle.shape(img)

# CODE FOR GETTING COORDINATES ON THE SCREEN WITHOUT PANDAS
# def get_mouse_click_coor(x, y):
#     print(x, y)
# turtle.onscreenclick(get_mouse_click_coor)
vannah = Revealer()
score = Scoreboard()
states = pd.read_csv("50_states.csv")
states_list = states.state.tolist()
missed_states = []

while len(score.answers) < 50:
    answer = screen.textinput(title="Name A State", prompt="Enter a state").title()
    if answer in score.answers:
        continue
    if answer in states_list:
        location = states[states["state"] == answer]
        x = location["x"].values[0]
        y = location["y"].values[0]
        vannah.write_answer(x, y, answer)
        score.answers.append(answer)
        score.clear()
        score.write_score()
    else:
        missed_states = [state for state in states_list if state not in score.answers]
        missed_states_df =pd.DataFrame(missed_states, columns=['state'])
        print("You should practice learning these states:\n",
              missed_states_df)
        missed_states_df.to_csv('missed_states.csv')
        break

if score.score == 50:
    vannah.congrats()
else:
    vannah.game_over(answer)

screen.exitonclick()
