import time
import random
from turtle import Screen
from player_car import car_manager
from enemy_car import Car_spawn
from scoreboorad_for_turtle_crossing import Scoreboard

# Screen Setup
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = car_manager()
cars = Car_spawn()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(player.move_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.04)  # Smooth but playable speed
    screen.update()

    # 1. Controlled Spawning (1 in 6 chance)
    if random.randint(1, 10) == 1:
        cars.create_car()
    
    cars.move_cars()

    # 2. Collision Detection
    for car in cars.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

    # 3. Level Up & Victory Logic (Stops at Level 2)
    if player.ycor() > 280:
        if scoreboard.level == 2:
            # VICTORY: Stop exactly here so Level 3 never shows
            scoreboard.game_over()
            screen.update()
            game_is_on = False
        else:
            # Transition from Level 1 to Level 2
            player.go_to_start()
            cars.level_up()
            scoreboard.increase_level()

screen.exitonclick()


























































































