import math


#this declares the class
class RectanglePrivate:
  def __init__(self, width = 1, height = 2): # Constructor sets variable values when created, will be 1 if no number is passed in
    self.__width = width # Variable is public - directly accesible outside of the class
    self.__height = height

  def getPerimeter(self): # Will return the perimeter
    return self.__width * 2 + self.__height * 2

  def getArea(self): # Will return the area
    return self.__width * self.__height 

  def setHeight(self, height): 
    if height > 2:
        self.__height = height

  def getWidth(self, width): 
    if width > 1:
        self.__width = width

  def __str__(self): # Format for how the object will be printed
    return "Width: "+ str(self.__width) + " Height: "+ str(self.__height) + " | Perimeter: " + str(round(self.getPerimeter())) + " | Area: " + str(round(self.getArea()))
