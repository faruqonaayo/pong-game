import random
import time
from turtle import Screen

from ball import Ball
from  paddle import Paddle
from scoreboard import ScoreBoard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")

# turning off animation
screen.tracer(0)
right_paddle = Paddle(350, 0)
left_paddle = Paddle(-350, 0)
ball = Ball()
scoreboard = ScoreBoard()

# screen listening for keystrokes
screen.listen()
screen.onkey(right_paddle.move_up, "Up")
screen.onkey(right_paddle.move_down, "Down")
screen.onkey(left_paddle.move_up, "w")
screen.onkey(left_paddle.move_down, "s")


game_on = True

while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # detecting collision with the wall
    if ball.ycor() > 300 or ball.ycor() < -300:
        # it needs to bounce
        ball.bounce_y()

    # collision with the right paddle
    if (ball.distance(right_paddle) < 50 and ball.xcor() > 320
            or ball.distance(left_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    # check if r paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    # check if the l paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.r_point()





screen.exitonclick()