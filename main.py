import tkinter
# BMI calculator

window = tkinter.Tk()
window.title("BMI Calculator")
window.config(padx=30, pady=30)

def calculate_bmi():
    height = height_input.get()
    weight = weight_input.get()

    if weight == "" or height == "":
        result_label.config(text="Enter both height and weight")
        return
    try:
        height = float(height)
        weight = float(weight)
    except ValueError:
        result_label.config(text="Enter valid number")
        return

    if height <= 0 or weight <= 0:
        result_label.config(text="Values must be greater than zero")
        return

    bmi = weight / (height  / 100) ** 2
    category = write_result(bmi)
    result_label.config(text=f"Your bmi: {bmi} - {category}")

def write_result(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight_input_label = tkinter.Label(window, text="Enter Your Weight (kg)")
weight_input_label.pack()

weight_input = tkinter.Entry(width=10)
weight_input.pack()


height_input_label = tkinter.Label(window, text="Enter Your Height (cm)")
height_input_label.pack()

height_input = tkinter.Entry(width=10)
height_input.pack()


calculate_button = tkinter.Button(window, text="Calculate", command=calculate_bmi)
calculate_button.pack()

result_label = tkinter.Label()
result_label.pack()
window.mainloop()























































