class Rectangle:
    """A class representing a rectangle with properties for width and height.

    This class provides methods to calculate the area and perimeter of the rectangle.
    """

    def __init__(self, width, height):
        """Initializes a new Rectangle object.

        Args:
            width (float or int): The width of the rectangle.
            height (float or int): The height of the rectangle.
        """
        # Assign the provided width to the instance variable
        self.width = width
        # Assign the provided height to the instance variable
        self.height = height

    def area(self):
        """Calculates and returns the area of the rectangle.

        Returns:
            float or int: The calculated area of the rectangle (width * height).
        """
        # Area is calculated as width multiplied by height
        return self.width * self.height

    def perimeter(self):
        """Calculates and returns the perimeter of the rectangle.

        Returns:
            float or int: The calculated perimeter of the rectangle (2 * (width + height)).
        """
        # Perimeter is calculated as 2 times the sum of width and height
        return 2 * (self.width + self.height)
    
    
    
    
r = Rectangle(5, 3)
print("AI Docs → Area:", r.area())
print("AI Docs → Perimeter:", r.perimeter())

r = Rectangle(7, 3)
print("AI Docs → Area:", r.area())
print("AI Docs → Perimeter:", r.perimeter())

