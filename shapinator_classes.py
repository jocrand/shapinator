import math   # using math.pi for calculations
from datetime import datetime   # want to include date and time in output file name

###########################################################################3
class Circle:
    """class Circle defines a circle shape
    Atrributes: radius:float
    Methods: change_radius(), calculate_circumference(), calculate_area()"""

    def __init__(self, radius = 1.0):
        # self.radius = radius
        self.set_radius(radius)

    def set_radius(self, r):
        if r > 0:
            self.radius = r
        else:
            raise InvalidDimensionException(r)

    def change_radius(self, radius):
        self.radius = radius

    def calculate_circumference(self):
        circumference = 2 * math.pi * self.radius
        return circumference

    def calculate_area(self):
        return math.pi * (self.radius ** 2)

    def __str__(self):
        return f"Circle: radius: {self.radius}"

######################################################################################
class Rectangle:
    """class Rectangle defines a square shape
    Atrributes: width:float, height:float
    Methods: change_width(), change_height(), calculate_perimeter(), calculate_area"""

    def __init__(self, width = 1.0, height = 1.0):
        self.width = width
        self.height = height

    def change_width(self, width):
        self.width = width

    def change_height(self, height):
        self.height = height

    def calculate_perimeter(self):
        perimeter = (2 * self.width) + (2 * self.height)
        return perimeter

    def calculate_area(self):
        return self.width * self.height

    def __str__(self):
        return f"Rectangle: width {self.width}, height {self.height}"

####################################################################################
class Collection:
    """Collection class
    Attributes: shapes:list
    Methods: add_shape(), __str__()"""

    def __init__(self):
        self.shapes = []  #initialized as an empty list

    def add_shape(self, shape):
        self.shapes.append(shape)
        print("Shape successfully added.")

    def display_collection(self):
        if len(self.shapes) > 0:
            print("\nYour shape collection:")
            for shape in self.shapes:
                print(shape)
        else:
            print("\nYour shape collection is empty!\n")


    def write_to_file(self):
        """This function writes the shapes in the collection to a text file."""
        if len(self.shapes) > 0:
            print("\nYour report is being generated...\n")
            # curr_date_time = datetime.now()
            curr_date_time = datetime.now().strftime("-%Y.%m.%d-%H%M")      #formats as:    year.month.day-hourmin
            
            # with open("shapinator_report.txt", 'w') as f:
            with open("shapinator_report"+str(curr_date_time)+".txt", 'w') as f:
                for item in self.shapes:
                    # f.write(item.__str__())
                    f.write(item.__str__() + '\n')     #puts each item on its own line in the file

#################################################
class InvalidDimensionException(Exception):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"Invalid dimension {self.value}: radius, width, height must be positive."