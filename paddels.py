from turtle import Turtle
class Paddle(Turtle):
  def __init__(self,postion):
    super().__init__()
    self.color("white")
    self.shape("square")
    self.shapesize(stretch_wid=5,stretch_len=1)
    self.penup()
    self.goto(postion)
  
  def up(self):
    self.goto(self.xcor(),self.ycor()+40)
  def down(self):
    self.goto(self.xcor(),self.ycor()-40)
    