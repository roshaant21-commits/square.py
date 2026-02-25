import turtle 

#creating canvas
turtle.Screen().bgcolor("blue")

sc = turtle.Screen()
sc.setup(400,400)

turtle.title("Welcome to roshaan turtle window")

#turtle object creation
board = turtle.Turtle()

#creating square
for i in range(4):
    board.forward(100)
    board.right(90)

i =i+1