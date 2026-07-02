# Remember to press Ctrl + S to save your code

# Tells the program the exact date of when it was run
from datetime import datetime

# Saves the user's input in their Downloads folder
import os
from pathlib import Path

def save_to_downloads(filename: str, content: str):
    """
    Save a text file to the user's Downloads folder.
    
    :param filename: Name of the file (e.g., 'example.txt')
    :param content: Text content to write into the file
    """
    try:
        # Get the user's home directory
        home = Path.home()

        # Construct the Downloads folder path
        downloads_path = home / "Downloads"

        # Ensure the Downloads folder exists
        if not downloads_path.exists():
            raise FileNotFoundError(f"Downloads folder not found at {downloads_path}")

        # Full file path
        file_path = downloads_path / filename

        # Writing table to file
        try:
            with open(file_path, "a", encoding="utf-8") as f:
                for row in data:
                    f.write(" | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(row))) + "\n")
            print(f"Data exported successfully to {file_path}")
        except OSError as e:
            print(f"Error writing file: {e}")

    except Exception as e:
        print(f"Error saving file: {e}")

# Asking the user for a valid float and nothing else
def valid_float_user(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

# Imports mathematical statements
import math

# List of acceptable user responses
Shape_list = ['circle', 'square', 'rectangle', 'triangle']

# A range for the "while" loop
number = 1

# Asking the user how many questions they want to solve and making sure that they input a valid response
while True:
    try:
        Question = int(input("How many questions do you want to solve? "))
        if Question > 0:
            # Implements the exact date of when the program was run into the name of the output file
            filename = f"calculation_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt" 
            break
        print("Please enter a valid integer.")
    except ValueError:
        print("Please enter a valid integer.")

# Using a "while" loop to repeat output based on the amount of questions the user wants to solve
while Question >= number:
    print("What 2D shape do you want to solve? ")
    print("Circle")
    print("Square")
    print("Rectangle")
    print("Triangle")
    while True:
        try: 
            Shape = input()
            Shape_lowercase = Shape.lower()
            if Shape_lowercase in Shape_list:
                break
            print("Please enter a valid shape.")  
        except ValueError:
            print("Please enter a valid shape.")
    number += 1

# Asks for input if the user's response is something in the list
    if Shape_lowercase in Shape_list:
        while True:
                try:       
                    AP = input("What do you want to solve: Area or Perimeter? ")
                    AP_lowercase = AP.lower()

# Prints specific output based on whether the user wants to solve either the area or the perimeter of a shape
                    if AP_lowercase == "area":

                        if Shape_lowercase == "circle":
                            Radius = valid_float_user("What is the Radius? ")
                            Answer = math.pi * (Radius)**2
                            Answer_rounded = round(Answer, 2)
                            print(f"Area of Circle = π x {Radius}^2 = {Answer_rounded}")
                            # Collecting data for the table
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Radius", Radius],
                                ["Answer", Answer_rounded]
                            ]
                            break
                        elif Shape_lowercase == "square":
                            Length = valid_float_user("What is the Length? ")
                            Answer = (Length)**2
                            Answer_rounded = round(Answer, 2)
                            print(f"Area of Square = {Length}^2 = {Answer_rounded}")
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Length", Length],
                                ["Answer", Answer_rounded]
                            ]
                            break
                        elif Shape_lowercase == "rectangle":
                            Length = valid_float_user("What is the Length? ")
                            Width = valid_float_user("What is the Width? ")
                            Answer = (Length) * (Width)
                            Answer_rounded = round(Answer, 2)
                            print(f"Area of Rectangle = {Length} x {Width} = {Answer_rounded}")
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Length", Length],
                                ["Width", Width],
                                ["Answer", Answer_rounded]
                            ]
                            break
                        elif Shape_lowercase == "triangle":
                            while True:
                                try:
                                    Known = input("What is Known: Base and Height, or All Three Sides? ")
                                    Known_lowercase = Known.lower()

                                    if Known_lowercase == "base and height":
                                        Base = valid_float_user("What is the Base? ")
                                        Height = valid_float_user("What is the Height? ")
                                        Answer = 1/2 * (Base) * (Height)
                                        Answer_rounded = round(Answer, 2)
                                        print(f"Area of Triangle = 1/2 x {Base} x {Height} = {Answer_rounded}")
                                        data = [
                                            ["Shape", Shape_lowercase],
                                            ["Area/Perimeter", AP_lowercase],
                                            ["Base and Height/All Three Sides", Known_lowercase],
                                            ["Base", Base],
                                            ["Height", Height],
                                            ["Answer", Answer_rounded]
                                        ]
                                        break
                                    elif Known_lowercase == "all three sides":
                                        Side_1 = valid_float_user("What is the Length of the First Side? ")
                                        Side_2 = valid_float_user("What is the Length of the Second Side? ")
                                        Side_3 = valid_float_user("What is the Length of the Third Side? ")
                                        Semi_Perimeter = ((Side_1) + (Side_2) + (Side_3)) / 2
                                        print(f"Semi Perimeter of Triangle = {Side_1} + {Side_2} + {Side_3} ÷ 2 = {Semi_Perimeter}")
                                        Answer = math.sqrt(float((Semi_Perimeter)*((Semi_Perimeter) - (Side_1))*((Semi_Perimeter) - (Side_2))*((Semi_Perimeter) - (Side_3))))
                                        Answer_rounded = round(Answer, 2) 
                                        print(f"Area of Triangle = √{Semi_Perimeter}({Semi_Perimeter} - {Side_1})({Semi_Perimeter} - {Side_2})({Semi_Perimeter} - {Side_3}) = {Answer_rounded}")
                                        data = [
                                            ["Shape", Shape_lowercase],
                                            ["Area/Perimeter", AP_lowercase],
                                            ["Base and Height/All Three Sides", Known_lowercase],
                                            ["Side 1", Side_1],
                                            ["Side 2", Side_2],
                                            ["Side 3", Side_3],
                                            ["Semi Perimeter", Semi_Perimeter],
                                            ["Answer", Answer_rounded]
                                        ]               
                                        break
                                    else:
                                        print("Please enter a valid response.")
                                    break
                                except ValueError:
                                    print("Error.")
                            break

                    elif AP_lowercase == "perimeter":

                        if Shape_lowercase == "circle":
                            Radius = valid_float_user("What is the Radius? ")
                            Answer = 2 * math.pi * (Radius)
                            Answer_rounded = round(Answer, 2)
                            print(f"Perimeter of Circle = 2 x π x {Radius} = {Answer_rounded}")
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Radius", Radius],
                                ["Answer", Answer_rounded]
                            ]
                            break
                        elif Shape_lowercase == "square":
                            Length = valid_float_user("What is the Length? ")
                            Answer = (Length) * 4
                            Answer_rounded = round(Answer, 2)
                            print(f"Perimeter of Square = {Length} x 4 = {Answer_rounded}")
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Length", Length],
                                ["Answer", Answer_rounded]
                            ]
                            break
                        elif Shape_lowercase == "rectangle":
                            Length = valid_float_user("What is the Length? ")
                            Width = valid_float_user("What is the Width? ")
                            Answer = 2 * (Length + Width)
                            Answer_rounded = round(Answer, 2)
                            print(f"Perimeter of Rectangle = 2 x ({Length} + {Width}) = {Answer_rounded}")
                            data = [
                                ["Shape", Shape_lowercase],
                                ["Area/Perimeter", AP_lowercase],
                                ["Length", Length],
                                ["Width", Width],
                                ["Answer", Answer_rounded]
                            ]
                            break 
                        elif Shape_lowercase == "triangle":
                            while True:
                                try:
                                    Known = input("What is Known: Base and Height, or All Three Sides? ")
                                    Known_lowercase = Known.lower()

                                    if Known_lowercase == "base and height":
                                        print("n/a")
                                        data = [
                                            ["Shape", Shape_lowercase],
                                            ["Area/Perimeter", AP_lowercase],
                                            ["Base and Height/All Three Sides", Known_lowercase],
                                            ["Answer", "n/a"]
                                        ]
                                        break
                                    elif Known_lowercase == "all three sides":
                                        Side_1 = valid_float_user("What is the Length of the First Side? ")
                                        Side_2 = valid_float_user("What is the Length of the Second Side? ")
                                        Side_3 = valid_float_user("What is the Length of the Third Side? ")
                                        Answer = (Side_1) + (Side_2) + (Side_3)
                                        Answer_rounded = round(Answer, 2)
                                        print(f"Perimeter of Triangle = {Side_1} + {Side_2} + {Side_3} = {Answer_rounded}")
                                        data = [
                                            ["Shape", Shape_lowercase],
                                            ["Area/Perimeter", AP_lowercase],
                                            ["Base and Height/All Three Sides", Known_lowercase],
                                            ["Side 1", Side_1],
                                            ["Side 2", Side_2],
                                            ["Side 3", Side_3],
                                            ["Answer", Answer_rounded]
                                        ]          
                                        break
                                    else:
                                        print("Please enter a valid response.")
                                    break
                                except ValueError:
                                    print("Error.")
                            break

                    else:
                        print("Please enter a valid area or perimeter.")
                except ValueError:
                    print("Error.")


# Calculating column widths for alignment
    col_widths = [max(len(str(row[i])) for row in data) for i in range(len(data[0]))]


# Tells the program what the name for the output file and the content inside it should be
    save_to_downloads(filename, data)