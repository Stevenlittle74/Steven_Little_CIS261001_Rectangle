class Rectangle:
    
    def __init__(self, height, width):
        self.height = height
        self.width = width

    
    def calculate_perimeter(self):
        return 2 * (self.height + self.width)

    
    def calculate_area(self):
        return self.height * self.width

  
    def print_rectangle(self):
        print(f"Rectangle Details:")
        print(f"Height: {self.height}")
        print(f"Width: {self.width}")
        print(f"Perimeter: {self.calculate_perimeter()}")
        print(f"Area: {self.calculate_area()}")


def main():
    
    rect1 = Rectangle(10, 5)
    rect2 = Rectangle(7, 3)

    
    rect1.print_rectangle()
    print()  
    rect2.print_rectangle()

if __name__ == "__main__":
    main()
