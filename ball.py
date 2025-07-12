from turtle import Turtle 
class Ball(Turtle):
  def __init__(self):
    super().__init__()
    self.shape("circle")
    self.color("red")
    self.penup()
    self.x_move=1
    self.y_move=1
    
  def move(self):
    self.goto((self.xcor()+self.x_move),(self.ycor()+self.y_move))

  def d_reverse(self):
    self.goto(self.xcor()+1,self.ycor()-1)
  def u_reverse(self):
    self.goto(self.xcor()-3,self.ycor()+1)