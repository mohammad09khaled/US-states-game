import turtle
import pandas
screen = turtle.Screen()
screen.title("U.S Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
data = pandas.read_csv("50_states.csv")
states = data.state.to_list()
gussed_states=[]

while len(gussed_states) < 50:
    answer_state = screen.textinput(title=f"{len(gussed_states)}/50 Guess the state",
                                    prompt="What's the state name")
    if answer_state is None:
        answer_state = "Exit"
    answer_state = answer_state.title()
    if answer_state == "Exit":
        missed_states = []
        for state in states:
            if state not in gussed_states:
                missed_states.append(state)
        new_data = pandas.DataFrame(missed_states)
        new_data.to_csv("missed_states.csv")
        break
    if answer_state in states:
        gussed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(int(state_data.x.item()), int(state_data.y.item()))
        t.write(answer_state, font=("Arial", 12, "bold"))


