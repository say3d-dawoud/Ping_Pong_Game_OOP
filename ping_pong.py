from turtle import Screen
from paddels import Paddle
from ball import Ball
import time
from score import score

# Window set up
window=Screen()
window.setup(800,600)
window.bgcolor("black")
default_time=0.0080

score=score()
window.tracer(0)
r_paddle= Paddle((350,0))
l_paddle= Paddle((-350,0))
ball=Ball()



game_on= True
time.sleep(1)
while game_on:
  # To control the ball speed
  if default_time <= 0 :
    default_time+= 0.005


  
  window.update()
  time.sleep(default_time)
  window.listen()

  # Paddels movement
  window.onkey(r_paddle.up,"Up")
  window.onkey(r_paddle.down,"Down")
  
  window.onkey(l_paddle.up,"w")
  window.onkey(l_paddle.down,"s")
  ball.move()

  # To reverse the ball
  if ball.ycor() > 280 or ball.ycor() < -280:
      ball.y_move *= -1

  # If the paddle hits the ball
  if (ball.xcor() >= 340 and  ball.distance(r_paddle) <= 55) or (ball.xcor() <= -340 and ball.distance(l_paddle) <= 55) :
    ball.x_move *= -1
    default_time -= 0.0005

  
  # If someone score a goal
  if ball.xcor() > 400:
    
    score.goto(-30,280)
    score.clear()
    default_time= 0.0080
    ball.goto(0,0)
    score.l_point()
    ball.x_move *= -1


  
  if ball.xcor() < -400:
    
    default_time=0.0080
    score.clear()
    score.goto(30,280)
    score.r_point()
    ball.goto(0,0)
    ball.x_move *= -1
    
    
window.exitonclick()