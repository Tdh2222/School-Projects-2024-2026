import math

# This declares the class
class Rectangle:
  def __init__(self, width = 1, height = 2): # Constructor sets variable values when created, will be 1 if no number is passed in
    self.width = width # Variable is public - directly accesible outside of the class
    self.height = height

  def getPerimeter(self): # Will return the perimeter
    return self.width * 2 + self.height * 2

  def getArea(self): # Will return the area
    return self.width * self.height 
  
  def setHeight(self, height):
    if height > 2:
        self.height = height

  def setWidth(self, width):
    if width > 1:
        self.width = width

  def __str__(self): # Format for how the object will be printed
    return "Width: "+ str(self.width) + " Height: "+ str(self.height) + " | Perimeter: " + str(round(self.getPerimeter())) + " | Area: " + str(round(self.getArea()))
    