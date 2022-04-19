import pygame
import numpy as np
import src.Car as Car

# colors in rgb values
'''
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
darkBlue = (0, 0, 128)
white = (255, 255, 255)
black = (0, 0, 0)
grey = (200, 200, 200)
pink = (255, 200, 200)
'''

class Car_graphics:
    def __init__(self):
        self.black = (0, 0, 0)
        self.grey = (200, 200, 200)

        self.scale = 0


    def draw_arrow(self, screen, source, dest):
        '''
        draws an arrow from source to dest on the screen
        '''
        scale_len = 0.1
        scalw_width = 0.07
        arrow_left = (dest[0] - scale_len * (dest[0] - source[0]) - scalw_width * (dest[1] - source[1]),
                      dest[1] - scale_len * (dest[1] - source[1]) + scalw_width * (dest[0] - source[0]))
        arrow_right = (dest[0] - scale_len * (dest[0] - source[0]) + scalw_width * (dest[1] - source[1]),
                       dest[1] - scale_len * (dest[1] - source[1]) - scalw_width * (dest[0] - source[0]))
        pygame.draw.line(screen, self.grey, source, dest, 2)
        pygame.draw.line(screen, self.grey, dest, arrow_left, 2)
        pygame.draw.line(screen, self.grey, dest, arrow_right, 2)


    def draw_sensor(self, screen, car):
        '''
        draws the 7 sensors as little dots on the screen
        '''
        sensor_pos = car.get_sensor_pos()
        for i in range(Car.Car.nb_sensors):
            pygame.draw.circle(screen, self.black, (int(sensor_pos[i][0] * self.scale), int(sensor_pos[i][1] * self.scale)), 1)


    def draw_rect(self, screen, car, pt1, pt2):
        '''
        draws rectangle normal to the car orientation with pt1 and pt2 as opposite corner points
        '''
        back_left = car.pos.translate(pt1[0], pt1[1])
        back_left = (back_left[0] * self.scale, back_left[1] * self.scale)
        back_right = car.pos.translate(pt1[0], pt2[1])
        back_right = (back_right[0] * self.scale, back_right[1] * self.scale)
        front_left = car.pos.translate(pt2[0], pt1[1])
        front_left = (front_left[0] * self.scale, front_left[1] * self.scale)
        front_right = car.pos.translate(pt2[0], pt2[1])
        front_right = (front_right[0] * self.scale, front_right[1] * self.scale)
        vector = (back_left, back_right, front_right, front_left)
        pygame.draw.polygon(screen, self.grey, vector, 2)


    def draw(self, screen, car, scale):
        '''
        draws the car depending on its scaled size and current position on the screen
        '''
        self.scale = scale

        self.draw_rect(screen, car, (-car.width / 2.0, -car.length / 2.0 - car.axle_pos), 
                                    (car.width / 2.0, car.length / 2.0 - car.axle_pos))
        self.draw_rect(screen, car, (-car.wheelbase / 2.0 - car.wheel_width / 2.0, - car.radius),
                       (-car.wheelbase / 2.0 + car.wheel_width / 2.0, car.radius))
        self.draw_rect(screen, car, (car.wheelbase / 2.0 - car.wheel_width / 2.0, - car.radius),
                       (car.wheelbase / 2.0 + car.wheel_width / 2.0, car.radius))
        

        source = (int(car.pos.x * self.scale), int(car.pos.y * self.scale))
        dest = (int(car.pos.x * self.scale + car.pos.v * self.scale * np.cos(car.pos.theta)),
                int(car.pos.y * self.scale + car.pos.v * self.scale * np.sin(car.pos.theta)))
        # draw arrow represents direction and velocity
        self.draw_arrow(screen, source, dest)
        self.draw_sensor(screen, car)
        return


if __name__ == "__main__":
    print("Car_graphics.py is not executable.")
    print("This file contains functions to draw the car on a pygame screen.")
