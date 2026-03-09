from turtle import Turtle
from random import randint



class car_manager(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(-10 ,-253)
        self.setheading(90)

    def move_up(self):
        self.forward(5)

    def go_to_start(self):
        self.goto(-10 ,-253)