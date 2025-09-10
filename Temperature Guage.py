while True:  # Start an infinite loop to allow multiple temperature conversions
    # Prompt the user to enter the starting and ending temperatures
    # Increment the ending temperature by 1 to include the end temperature in the range
    start = int(input('Enter the starting temperature in Fahrenheit: '))
    end = int(input('Enter the ending temperature in Fahrenheit: ')) + 1

    # Define the degree symbol using the chr function (176 is the unicode point for the degree symbol)
    degree = chr(176)

    # Print the header for the temperature conversion table
    print('Temperature Table')
    print('--------------------------------')

    # Loop through each temperature from the starting value to the ending value (inclusive)
    for fahrenheit in range(start, end):
        # Convert Fahrenheit to Celsius using the formula: (F - 32) * 5/9
        celsius = (fahrenheit - 32) * (5 / 9)
        
        # Print the temperature conversion. Add a caution message if the temperature is below freezing (0°C)
        if celsius <= 0:
            print(f"{fahrenheit:.2f}{degree}F -----> {celsius:.2f}{degree}C ------> Freezing conditions. Take caution.")
        else:
            print(f"{fahrenheit:.2f}{degree}F -----> {celsius:.2f}{degree}C")

    # Print a separator line for better readability of the output
    print('------------------------------')

    # Prompt the user to decide whether to perform another temperature conversion
    continue_response = input("Do you want to convert more temperatures? (y/n): ").strip().lower()
    
    # If the user does not respond with 'y', exit the loop
    if continue_response != 'y':
        print("Thank you for using Temperature Converter")
        break  # Exit the while loop if the user chooses not to continue