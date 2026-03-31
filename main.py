import turtle
import pandas as pd


# I load the state data and grab the list of all 50 states
data = pd.read_csv("50_states.csv")
states_list = data['state'].to_list()
print(states_list)


# I set up the screen and use the blank US map as the background shape
screen = turtle.Screen()
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

guessed_states = []

# I keep asking for states until all 50 are guessed
while len(guessed_states) < 50:
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct ",
                                    prompt = "What's another state's name? ").title()

    # If the user types Exit, I save the missed states to a CSV and stop
    if answer_state == "Exit":
        missing_states = []
        for state in states_list:
            if state not in guessed_states:
                missing_states.append(state)
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("States_to_learn.csv")
        break

    # If the guess is correct, I write the state name on the map at its coordinates
    if answer_state in states_list:
        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data["state"] == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state)

# I keep the window open after the game ends
screen.mainloop()