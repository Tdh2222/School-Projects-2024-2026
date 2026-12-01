#problem 7. turtle shapes with functions(stinky)
import turtle

#defining things
myturtle = turtle.Turtle()
myTort2 = turtle.Turtle()
myTort3 = turtle.Turtle()
myTort4 = turtle.Turtle()
window = turtle.Screen() 

#setting up the grid
myturtle.goto(300,0)
myturtle.goto(-300,0)
myturtle.goto(0,0)
myturtle.goto(0,300)
myturtle.goto(0,-300)

#setting up the stupid functions
def drawRectangle(color="black", x=0, y=0, width=30, height=30, direction=0):
    myTort2.penup()
    myTort2.fillcolor(color)
    myTort2.goto(x, y)
    myTort2.pendown()
    myTort2.begin_fill()        #Aarons said couldve put this in a for loop
    myTort2.left(direction)
    myTort2.forward(width)
    myTort2.left(90)
    myTort2.forward(height)
    myTort2.left(90)
    myTort2.forward(width)
    myTort2.left(90)
    myTort2.forward(height)
    myTort2.end_fill()
def drawPolygon(color="black", x=0, y=0, numsides=4, length =30):
    myTort3.penup()
    myTort3.fillcolor(color)
    myTort3.goto(x,y)
    myTort3.pendown()
    myTort3.begin_fill()
    for i in range(5):
        myTort3.left(72)
        myTort3.forward(length)
    myTort3.end_fill()
def drawCircle(color="black", x=0, y=0, radius=50):
    myturtle.penup()
    myturtle.fillcolor(color)
    myturtle.goto(x, y)
    myturtle.pendown()
    myturtle.begin_fill()
    myturtle.circle(radius)
    myturtle.end_fill()

#cirlces
#drawCircle(color="white", x=200, y=-300, radius=175)
drawCircle(color="black", x=200, y=-300, radius=150)
drawCircle(color="blue", x=200, y=-250, radius=100)
drawCircle(color="red", x=200, y=-200, radius=50)
drawCircle(color="yellow", x=200, y=-180, radius=25)

#squares
drawRectangle(color="red", x=10, y=5, width=300, height=300)
drawRectangle(color="green", x=10, y=153, width=212, height=212, direction=45)
drawRectangle(color="yellow", x=82, y=230, width=150, height=150, direction=45)
drawRectangle(color="blue", x=155, y=225, width=105, height=105, direction=45)
drawRectangle(color="orange", x=192, y=190, width=75, height=75, direction=45)

#polygons
drawPolygon(color="red", x=-110, y=5, numsides=4, length =230)
drawPolygon(color="green", x=-145, y=35, numsides=4, length =170)
drawPolygon(color="yellow", x=-165, y=75, numsides=4, length =120)
drawPolygon(color="blue", x=-185, y=105, numsides=4, length =70)

#hashtag thing
drawRectangle(color="yellow", x=-140, y=-130, width=25, height=210, direction=90)
drawRectangle(color="blue", x=-230, y=-130, width=25, height=210, direction=90)
drawRectangle(color="red", x=-310, y=-165, width=25, height=210, direction=180)
drawRectangle(color="green", x=-310, y=-280, width=25, height=210, direction=90)

window.mainloop()