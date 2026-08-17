# Ask for the the Number of total notebooks and how many can fit in each box
Total_notebooks = int(input("Enter total number of notebooks: "))
Box = int(input("Enter how many notebooks can fit inside a box: "))

# Display back the inputed Total amount of notebooks
print("The total number of notebooks are", Total_notebooks)
# and how many can be put in a box
print("The amount of notebooks that can be put inside a box is", Box)

# Calculations
# This will calculate how many boxes can be filled
Full_boxes = Total_notebooks // Box
# And this will display the amount of notebooks that cant be put in the boxes
Loose_notebooks = Total_notebooks % Box

# Displaying the calculations
print("The number of full boxes is", Full_boxes)
print("The number of loose notebooks is", Loose_notebooks)

# This needs its own handling because the if statement will only sometimes display when it meets the criteria
# Displaying if there were no boxes filled and how many loose notebooks will go into the loose pack
# Will display when there are no boxes filled
if Full_boxes == 0:
    print("No full box was filled")
# Displays how many of the loose books will go in the loose pack
print(Loose_notebooks, "Loose notebooks will go in the loose pack")