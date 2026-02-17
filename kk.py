# Supermarket Vegetable Selection App

# Vegetable Categories
leafy_vegetables = ["Spinach", "Lettuce", "Cabbage", "Fenugreek"]
ground_vegetables = ["Potato", "Carrot", "Onion", "Radish"]
iron_rich_vegetables = ["Spinach", "Broccoli", "Beetroot", "Kale"]

def show_menu():
    print("\nWelcome to the Supermarket!")
    print("Choose a category to explore:")
    print("1. Leafy Vegetables 🥬")
    print("2. Ground Vegetables 🥔")
    print("3. Iron-rich Vegetables 🥦")
    print("4. Exit")

def show_vegetables(category):
    if category == 1:
        print("\nYou chose Leafy Vegetables:")
        for veg in leafy_vegetables:
            print(f" - {veg}")
    elif category == 2:
        print("\nYou chose Ground Vegetables:")
        for veg in ground_vegetables:
            print(f" - {veg}")
    elif category == 3:
        print("\nYou chose Iron-rich Vegetables:")
        for veg in iron_rich_vegetables:
            print(f" - {veg}")
    else:
        print("Invalid category!")

def main():
    while True:
        show_menu()
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice == 4:
                print("Thank you for visiting! 🛒")
                break
            else:
                show_vegetables(choice)
        except ValueError:
            print("Please enter a valid number.")

# Run the appp
main()
