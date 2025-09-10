# Calculate the property tax from the value and tax rate
def calculate_property_tax(property_value, tax_rate=0.0065):
    """
    Calculate the property tax based on the property value and tax rate.

    :param property_value: The value of the property
    :param tax_rate: The tax rate (default is 0.0065)
    :return: The calculated property tax
    """
    return property_value * tax_rate

def get_valid_property_value(property_number):
    """
    Prompt user to enter a valid property value.

    :param property_number: The property number to be used in the prompt
    :return: A valid property value as a float
    """
    while True:
        try:
            # Prompt user for property value input
            value = float(input(f"Enter value for property {property_number}: $"))
            
            # Check if the value is positive
            if value <= 0:
                print("Value must be greater than zero. Try again.")  # Must be a positive number
            else:
                return value  # Return valid property value
        except ValueError:
            print("Invalid input. Enter a numeric value.")  # Handle non-numeric inputs

# Main loop
while True:
    print("Please enter the property values for 3 lots.")

    # Initialize total tax to 0
    total_tax = 0

    # Loop to get property values and calculate taxes
    for i in range(1, 4):
        # Get property value
        property_value = get_valid_property_value(i)
        
        # Calculate tax for the current property
        property_tax = calculate_property_tax(property_value)
        
        # Print the tax for the current property
        print(f"Property {i} Tax: ${property_tax:.2f}")
        
        # Add the tax to the total tax
        total_tax += property_tax

    # Print the total tax for all properties
    print(f"Total Property Tax: ${total_tax:.2f}")

    # Ask the clerk if they want to calculate taxes for a new list of properties
    if input("Calculate tax for another list of properties? (y/n): ").strip().lower() != 'y':
        print("Exiting.")
        break  # Exit the loop if the user does not want to continue