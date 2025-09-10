import math

# Constants for menu options
AREA_CIRCLE = 1
CIRCUMFERENCE_CIRCLE = 2
AREA_RECTANGLE = 3
PERIMETER_RECTANGLE = 4
EXIT_PROGRAM = 5

def calculate_area_circle(radius):
# Calculate the area of a circle using the provided radius
    area = round(math.pi * radius ** 2, 3)
    return area

def calculate_circumference(radius):
# Calculate the circumference of a circle based on its radius
    circumference_value = round(2 * math.pi * radius, 3)
    return circumference_value

def calculate_area_rectangle(length, width):
# Calculate the area of a rectangle using its length and width
    area = round(length * width, 3)
    return area

def calculate_perimeter_rectangle(length, width):
# Calculate the perimeter of a rectangle using its dimensions
    perimeter = round(2 * (length + width), 3)
    return perimeter

def display_menu():
# Present the available options to the user in a clear format
    print()
    print('**** Welcome to the Geometry Calculator ****')
    print('\t Menu')
    print('\t Select an option:')
    print('\t 1. Calculate Area of a Circle')
    print('\t 2. Calculate Circumference of a Circle')
    print('\t 3. Calculate Area of a Rectangle')
    print('\t 4. Calculate Perimeter of a Rectangle')
    print('\t 5. Exit the Program')
    print()

def main():
# Main loop for the program that handles user interaction
    option = 0  # Start with an invalid option

    while option != EXIT_PROGRAM:
        display_menu()  # Show menu to the user
        option = int(input('Enter your choice: '))

        if option == AREA_CIRCLE:
            radius = float(input('Enter the radius of the circle: '))
            print('Area of the circle:', calculate_area_circle(radius))
        elif option == CIRCUMFERENCE_CIRCLE:
            radius = float(input('Enter the radius of the circle: '))
            print('Circumference of the circle:', calculate_circumference(radius))
        elif option == AREA_RECTANGLE:
            length = float(input('Enter the rectangle length: '))
            width = float(input('Enter the rectangle width: '))
            print('Area of the rectangle:', calculate_area_rectangle(length, width))
        elif option == PERIMETER_RECTANGLE:
            length = float(input('Enter the rectangle length: '))
            width = float(input('Enter the rectangle width: '))
            print('Perimeter of the rectangle:', calculate_perimeter_rectangle(length, width))
        elif option == EXIT_PROGRAM:
            print('Exiting the program. Goodbye!')
        else:
            print('Invalid option, please try again.')

# Start the program
main()