from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 20
MOVE_INCREMENT = 30


class Car_spawn:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE
        self.upgrade_car_speed=MOVE_INCREMENT

    def create_car(self):

            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)  # Makes it look like a car
            new_car.penup()
            new_car.color(random.choice(COLORS))


            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)

            self.all_cars.append(new_car)

    def move_cars(self):

        for car in self.all_cars:
            car.backward(self.car_speed)

    def level_up(self):
        for car in self.all_cars:
            car.backward(self.upgrade_car_speed)
