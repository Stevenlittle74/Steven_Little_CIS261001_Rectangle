class Rectangle:
    # Constructor to initialize height and width
    def __init__(self, height, width):
        self.height = height
        self.width = width

    # Method to calculate perimeter
    def calculate_perimeter(self):
        return 2 * (self.height + self.width)

    # Method to calculate area
    def calculate_area(self):
        return self.height * self.width

    # Method to print rectangle details
    def print_rectangle(self):
        print(f"\nRectangle Details:")
        print(f"Height: {self.height}")
        print(f"Width: {self.width}")
        print(f"Perimeter: {self.calculate_perimeter()}")
        print(f"Area: {self.calculate_area()}")


def main():
    while True:  # Loop until user chooses to stop
        try:
            height = float(input("Enter the height of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))

            rect = Rectangle(height, width)
            rect.print_rectangle()

        except ValueError:
            print("Invalid input! Please enter numeric values for height and width.")

        # Ask if user wants to continue
        choice = input("\nDo you want to calculate another rectangle? (y/n): ").strip().lower()
        if choice not in ("y", "yes"):
            print("Exiting program. Goodbye!")
            break


if __name__ == "__main__":
    main()
