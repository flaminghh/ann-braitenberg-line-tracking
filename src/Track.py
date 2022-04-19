import numpy as np
import pygame
import pickle
import os
from os import path
from PIL import Image
import matplotlib.pyplot as plt
import time

import src.Helper as helper
import src.Car as Car

"""
zone definition
"""
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
white = (255, 255, 255)
black = (0, 0, 0)
cyan = (0, 255, 255)
"""
scale: 1 m = 500 pixel
track width dimension = meter
"""

colors = ('b', 'g', 'k', 'k', 'm', 'y', 'r')


class Track():
    '''
    Manages the track. 
    The information of a track layout is stored as a pickle and a png in the folder /trackset.
    '''
    def __init__(self, track_settings=None):
        self.seed = 0
        self.rng = 0
        
        # configuration:
        self.min_track_width = 0.01 # in m
        self.max_track_width = 0.15 # in m
        self.ref_area_size = (2, 2) # referential area_size to calculate an appropriate number of track points
        self.ref_num_track_points = 15 # referential number of track points
        self.var_track_points = 5 # variance of the possible track points
        self.min_number_track_points = 10 # minimum number of track points
        self.min_area_width = 1 # in m
        self.max_area_width = 3 # in m
        self.min_area_height = 1 # in m
        self.max_area_height = 3 # in m
        self.n_bspline = 1000
        self.intersect_steps = 10

        if isinstance(track_settings, tuple):
            self.min_track_width = track_settings[0]
            self.max_track_width = track_settings[1]
            self.ref_num_track_points = track_settings[2]
            self.var_track_points = track_settings[3]
            self.min_area_width = track_settings[4]
            self.max_area_width = track_settings[5]
            self.min_area_height = track_settings[4]
            self.max_area_height = track_settings[5]
        
        self.steps_per_meter = 7600 # finishes 1m in 7600 steps

        """
        track:
        """

        self.track_x = 0
        self.track_y = 0
        #self.track_xy = []
        self.rgbarray = 0 # contains the rgb values of each point in the environment as a 3D array
        self.background_route = 0
        self.start_position = (0, 0, 0)
        self.folder = 0
        self.area_height = 0
        self.area_width = 0
        self.track_width = 0
        self.num_points = 0
        self.namefile = 0

        self.screen_size = (800,800)
        self.scale = 1

        
    def set_track(self):
        """
        Loads or creates the track depending on the given seed and width.
        """
        self.folder = 'trackset/'
        if path.exists('trackset/' + str(self.namefile) + '.png') and path.exists('trackset/' + str(self.namefile) + '.pckl'):
            # print('yes')
            f = open('trackset/' + str(self.namefile) + '.pckl', 'rb')
            x, y = pickle.load(f)
            f.close()
        else:
            #print('no')
            # print(namefile, self.track_width, 0)
            # x, y = neu_route(namefile, self.track_width, 0)  # 1:circle
            x, y = self.new_route(0) # 0 -> start-destination-track
            f = open('trackset/' + str(self.namefile) + '.pckl', 'wb')
            pickle.dump([x, y], f)
            f.close()

        self.set_start_parameter(x, y)

    def set_start_parameter(self, x, y):
        """
        Sets the start parameter, which includes the x and y position of the car as well as its orientation.
        Sets a default rgbarray.
        """

        img = Image.open(self.folder + str(self.namefile) + '.png').convert('RGB')
        data = np.asarray(img)
        img.close()
        data = data.transpose(1,0,2)
        self.rgbarray = data

        # set self.track_x and self.track_y:
        self.track_x = np.array(x * self.area_width)
        self.track_y = np.array((1 - y) * self.area_height)
        # print(x[0], y[0])
        
        # set the car start orientation towards the fourth track point:
        p0 = [y[0] + 1, x[0]]
        p1 = [y[0], x[0]]
        p2 = [y[3], x[3]]

        v0 = np.array(p0) - np.array(p1)
        v1 = np.array(p2) - np.array(p1)

        radian = np.math.atan2(np.linalg.det([v0, v1]), np.dot(v0, v1)) - np.pi/2

        # - np.cos(radian) * 0.06 -> sets the car 6cm backwards, so that the sensors are slighty in  front of the start line
        self.start_position = (self.track_x[0] - np.cos(radian) * 0.06, 
                               self.track_y[0] - np.sin(radian) * 0.06, 
                               radian)

    def next_track(self, track_ID, width):
        """
        Sets a new track, similar to the constructors routine.
        """
        self.seed = track_ID
        self.rng = np.random.RandomState(self.seed)

        self.track_width = (self.max_track_width-self.min_track_width
                                ) * self.rng.random() + self.min_track_width
        if width != 0:
            self.track_width = width

        self.area_width = (self.max_area_width-self.min_area_width
                                ) * self.rng.random() + self.min_area_width
        self.area_height = (self.max_area_height-self.min_area_height
                                ) * self.rng.random() + self.min_area_height

        self.num_points = self.set_random_points()
        self.namefile = str(self.seed)+'_width_'+str(int(self.track_width*1000))+'_num_points_'+str(self.num_points)+'_area_'+str(int(self.area_width*1000))+'x'+str(int(self.area_height*1000))

        self.set_track()


    def set_scale(self):
        """
        Calculates the scaling from pixel to meter, depending on the screen_size.
        """
        ratio = self.area_height / self.area_width
        if ratio*self.screen_size[0] > self.screen_size[1]:
            self.scale = self.screen_size[1] / self.area_height
        else:
            self.scale = self.screen_size[0] / self.area_width

    def set_random_points(self):
        """
        Determines a random number of points in the track area. The final route will depend on these points.
        The constants like the referential number of points are set in the constructor.
        The number of points depends on the area size. A bigger area leads more likely to more route points.
        """
        mean_num_points = int((self.area_width * self.area_height) / (self.ref_area_size[0] * self.ref_area_size[1]) * self.ref_num_track_points)
        randleng = self.rng.randint(max(self.min_number_track_points, mean_num_points - self.var_track_points), 
                                           max(self.min_number_track_points+1, mean_num_points + self.var_track_points))
        return randleng


    def new_route(self, variant):
        """
        Determines a track which doesn't cross itself (like the number 8).
        Returns two arrays x,y. x includes all x coordinates of the route, y vice versa.
        """
        while (True):
            while (True):
                rerun = 0
                cv = helper.rand_knot(self.num_points, self.rng)
                # print(len(cv))
                # print(cv)

                # test if still intersect
                for a in range(len(cv) - 1):
                    p1 = np.array([cv[a - 1, 0], cv[a - 1, 1]])
                    p2 = np.array([cv[a, 0], cv[a, 1]])
                    p3 = np.array([cv[a + 1, 0], cv[a + 1, 1]])

                    ba = p1 - p2
                    bc = p3 - p2

                    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
                    angle = np.arccos(cosine_angle)
                    # print(angle)
                    # print(np.degrees(angle))
                    if np.degrees(angle) < 45 or np.degrees(angle) > 360 - 45:
                        rerun = 1
                    for b in range(a + 2, len(cv) - 1):
                        interp = helper.line_intersect(cv[a, 0], cv[a, 1], cv[a + 1, 0], cv[a + 1, 1], cv[b, 0], cv[b, 1],
                                                cv[b + 1, 0],
                                                cv[b + 1, 1])
                        if isinstance(interp, tuple):
                            # print('will be intersect')
                            rerun = 1
                if rerun == 0 and len(cv) > 4:
                    break

            for d in range(3, 4):
                rerun = 0
                p = helper.bspline(cv, n=self.n_bspline, degree=d, periodic=variant)  # random.randint(0, 1))
                x, y = p.T
                for a in range(0, len(x) - 1, self.intersect_steps):
                    for b in range(a + 2, len(x) - 3, self.intersect_steps):
                        interp = helper.line_intersect(x[a], y[a], x[a + 1], y[a + 1], x[b], y[b], x[b + 1],
                                                y[b + 1])
                        if isinstance(interp, tuple):
                            # print('will be intersect')
                            # print(x[a], y[a],x[b], y[b])
                            rerun = 1
                # plt.plot(x, y, 'k-', color=colors[d % len(colors)], linewidth=1)

            if rerun == 1 or max(cv[:, 0]) - min(cv[:, 0]) < 0.6 or max(cv[:, 1]) - min(cv[:, 1]) < 0.6:
                continue
            else:
                break

        return self.save_route(x, y)


    def save_route(self, x, y, d=3):
        """
        Saves the plotted route as a png. A pixel corresponds to 1 mm.
        """
        dpi = 10 * 2.54 # 1mm equals 1 pixel
        #print('width: ', self.track_width)
        thickness = (self.track_width * 1000) * 72 / dpi # track_width to mm; *72/dpi is an internal scaling factor for pyplot to plot in mm
        x1, y1 = x, y
        x = x * self.area_width
        y = y * self.area_height
        # plt.figure(frameon=False)

        plt.plot(x, y, 'k-', label='Degree %s' % d, linewidth=thickness)

        dist = 0
        check = 0
        distall = helper.total_distance(x,y)
        for a in range(len(x) - 1):
            dist = dist + np.sqrt((x[a]-x[a + 1])**2 + (y[a]-y[a + 1])**2)
            if dist >= distall * check / 20:
                plt.plot(x[a], y[a],'c', marker=".", markersize=thickness)
                check = check + 1
        
        plt.plot(x, y, 'b-', linewidth=thickness / 10)
        plt.plot(x[-2:], y[-2:], 'r--', linewidth=thickness)
        plt.plot(x[0:2], y[0:2], 'g--', linewidth=thickness)


        #i=0
        #while i < max((self.area_width, self.area_height)):
        #    plt.plot((i,i), (0,self.area_height), 'b', linewidth=30)
        #    plt.plot((0, self.area_width), (self.area_height-i, self.area_height-i), 'b', linewidth=30)
        #    i += 0.2
    
        plt.axis('off')
        plt.minorticks_on()
        # plt.legend()
        # plt.xlabel('x')
        # plt.ylabel('y')
        # plt.xlim(min(cv[:, 0]) - 0.1, max(cv[:, 0]) + 0.1)
        # plt.ylim(min(cv[:, 1]) - 0.1, max(cv[:, 1]) + 0.1)
        plt.xlim(0, self.area_width)
        plt.ylim(0, self.area_height)
        #plt.gca().set_aspect('equal', adjustable='box')
        #plt.figure(dpi=dpi)
        fig = plt.gcf()
        fig.tight_layout(pad=0)
        fig.set_size_inches(self.area_width*100/2.54, self.area_height*100/2.54)

        fig.savefig(self.folder+str(self.namefile) + '.png', dpi=dpi) #, bbox_inches='tight', pad_inches=0
        # print('saved')
        plt.close()
    
        return x1, y1


    def display_track(self, screen):
        '''
        displays the track on screen with screen.blit()
        '''
        screen.blit(self.background_route, [0, 0])

    
    def scale_bg_picture(self):
        '''
        Sets the background picture of the track layout on screen.
        '''
        start = time.time()
        while self.folder == 0:
            time.sleep(0.1)
            if time.time() - start > 10:
                print("No track initialized. Call Environments next_track()")
                os._exit(2)
        self.background_route = pygame.image.load(self.folder + str(self.namefile) + '.png').convert()

        factor = self.area_height / self.area_width
        if factor*self.screen_size[0] > self.screen_size[1]:
            factor = self.area_width / self.area_height
            self.background_route = pygame.transform.scale(self.background_route,
                                                       (int(self.screen_size[1]*factor), self.screen_size[1])).convert()
        else:
            self.background_route = pygame.transform.scale(self.background_route,
                                                       (self.screen_size[0], int(self.screen_size[0]*factor))).convert()

        self.set_scale()

    # def pos_on_track_mthd(self, sens_position):

    def draw_sensor_status(self, screen, sensor_state):
        '''
        Determines for all 7 sensors the status (on/off track) and draws it as green/red circles on screen
        '''
        for i in range(Car.Car.nb_sensors):
            #red if sensor_pos is not on displayed area or not on track (screen is white at the position)
            if sensor_state[i] == 0:
                pygame.draw.circle(screen, red, (int(self.screen_size[0]/3+i*self.screen_size[0]/18), int(self.screen_size[1]*19/20)), int(self.scale/20))
                # print('red')
            else:
                pygame.draw.circle(screen, green, (int(self.screen_size[0]/3+i*self.screen_size[0]/18), int(self.screen_size[1]*19/20)), int(self.scale/20))
                # print('green')
        # pygame.draw.circle(screen, color, pos, 25)

    def total_expected_steps(self):
        distance = helper.total_distance(self.track_x, self.track_y)
        total_expected_steps = distance * self.steps_per_meter
        return int(total_expected_steps)

    def compute_sensor_distance(self, car):
        point, i = car.get_closest_point_sensor(self)

        # determine second closest point -> point_2
        dist1 = 10000
        if i+1 < len(self.track_x):
            dist1 = np.sqrt((car.pos.x - self.track_x[i+1])**2 +
                            (car.pos.y - self.track_y[i+1])**2)
        dist2 = np.sqrt((car.pos.x - self.track_x[i-1])**2 +
                            (car.pos.y - self.track_y[i-1])**2)
        if dist1 < dist2:
            nd_index = i+1
        else:
            nd_index = i-1

        point_2 = (self.track_x[nd_index], self.track_y[nd_index])

        pos_x, pos_y = car.get_sensor_pos()[3]

        # calculate closest distance between sensor and straight through the two closest points
        dist = (abs((pos_x - point[0])*(point_2[1]-point[1]) - (point_2[0] - point[0]) * (pos_y - point[1])) 
                / np.sqrt((point_2[0] - point[0])**2 + (point_2[1] - point[1])**2))


        #dist = np.sqrt((pos_x - point[0])**2 +
        #               (pos_y - point[1])**2)
        
        if i-1 > 0:
            track_vec = (self.track_x[i] - self.track_x[i-1], self.track_y[i] - self.track_y[i-1])
        else:
            track_vec = (self.track_x[i+1] - self.track_x[i], self.track_y[i+1] - self.track_y[i])
            
        car_vec = (pos_x - self.track_x[i], pos_y - self.track_y[i])
        det = track_vec[0] * car_vec[1] - track_vec[1] * car_vec[0]
        if det < 0:
            dist = -1 * dist

        return dist

    def load_institut_track(self):
        """
        Loads a digital version of the route at the IDS.
        """
        self.namefile = 'institut_track'
        self.track_width = 0.018
        self.area_height = 2
        self.area_width = 2
        self.folder = 'trackset/'

        if path.exists('trackset/institut_track.png'):
            # print('yes')
            f = open('trackset/institut_track.pckl', 'rb')
            x, y = pickle.load(f)
            f.close()
        else:
            while (True):
                cv = [[0.5, 0.3375], [0.55, 0.3375], [0.6, 0.3375], [0.65, 0.3375], [0.7, 0.3375], [0.7575, 0.3375],
                      [0.7755, 0.3401], [0.7855, 0.3424], [0.7955, 0.3452], [0.8055, 0.3485], [0.8155, 0.3535], [0.8255, 0.3587], 
                      [0.8355, 0.3649], [0.8455, 0.3718], [0.8555, 0.3801], [0.8655, 0.39], [0.8755, 0.4024], [0.8855, 0.4173],
                      [0.8955, 0.4392], [0.9055, 0.4762],
                      [0.9055, 0.5277], [0.8955, 0.566], [0.8855, 0.585], [0.8755, 0.5991], [0.8655, 0.6108], [0.8555, 0.6208],
                      [0.8455, 0.6289], [0.8355, 0.6356], [0.8255, 0.6418], [0.8155, 0.6470], [0.8055, 0.6512], [0.7955, 0.6547],
                      [0.7855, 0.6578], [0.7755, 0.6599], [0.7655, 0.6612], [0.7555, 0.6625], [0.7455, 0.6625], [0.7355, 0.6625], 
                      [0.7255, 0.6622], [0.7155, 0.6588], [0.7055, 0.6559], [0.6955, 0.6520], [0.6855, 0.6468], [0.6755, 0.6404], 
                      [0.6655, 0.6327], [0.6555, 0.6231], [0.6455, 0.6112], [0.6355, 0.5940], [0.6255, 0.5563], [0.6155, 0.5055],
                      [0.6055, 0.4756], [0.5955, 0.4613], [0.5855, 0.4487], [0.5755, 0.4396], [0.5655, 0.4323], [0.5555, 0.4266],
                      [0.5455, 0.4221], [0.5355, 0.4180], [0.5255, 0.4149], [0.5155, 0.4130], [0.5055, 0.4120], [0.4955, 0.4115],
                      [0.5, 0.4115], [0.49, 0.412], [0.48, 0.413], [0.47, 0.4149], [0.46, 0.418], [0.45, 0.4221], [0.44, 0.4266], 
                      [0.43, 0.4323], [0.42, 0.4396], [0.41, 0.4487], [0.4, 0.4613], [0.39, 0.4756], [0.38, 0.5055], [0.37, 0.5563], 
                      [0.36, 0.594], [0.35, 0.6112], [0.34, 0.6231], [0.33, 0.6327], [0.32, 0.6404], [0.31, 0.6468], [0.3, 0.652], 
                      [0.29, 0.6559], [0.28, 0.6588], [0.27, 0.6622], [0.26, 0.6625], [0.25, 0.6625], [0.24, 0.6625], [0.23, 0.6612], 
                      [0.22, 0.6599], [0.21, 0.6578], [0.2, 0.6547], [0.19, 0.6512], [0.18, 0.647], [0.17, 0.6418], [0.16, 0.6356], 
                      [0.15, 0.6289], [0.14, 0.6208], [0.13, 0.6108], [0.12, 0.5991], [0.11, 0.585], [0.1, 0.566], [0.09, 0.5277],
                      [0.09, 0.4762], [0.1, 0.4392], [0.11, 0.4173], [0.12, 0.4024], [0.13, 0.39], [0.14, 0.3801], 
                      [0.15, 0.3718], [0.16, 0.3649], [0.17, 0.3587], [0.18, 0.3535], [0.19, 0.3485], [0.2, 0.3452], [0.21, 0.3424], 
                      [0.22, 0.3401], 
                      [0.2425, 0.3375], [0.3, 0.3375], [0.35, 0.3375], [0.4, 0.3375], [0.45, 0.3375]]
                cv = np.array(cv)
                # print(len(cv))
                #print(cv)

                for d in range(2, 3):
                    p = helper.bspline(cv, n=self.n_bspline, degree=d, periodic=True)
                    x, y = p.T

                break

            self.save_route(x, y, 2)

            f = open('trackset/' + str(self.namefile) + '.pckl', 'wb')
            pickle.dump([x, y], f)
            f.close()

        img = Image.open(self.folder + str(self.namefile) + '.png').convert('RGB')
        data = np.asarray(img)
        img.close()
        data = data.transpose(1,0,2)
        self.rgbarray = data

        # set self.track_x and self.track_y:
        self.track_x = np.array(x * self.area_width)
        self.track_y = np.array((1 - y) * self.area_height)
        # print(x[0], y[0])
        
        # set the car start orientation towards the fourth track point:
        p0 = [y[0] + 1, x[0]]
        p1 = [y[0], x[0]]
        p2 = [y[3], x[3]]

        v0 = np.array(p0) - np.array(p1)
        v1 = np.array(p2) - np.array(p1)

        radian = np.math.atan2(np.linalg.det([v0, v1]), np.dot(v0, v1)) - np.pi/2

        # + np.cos(radian) * 0.06 -> sets the car 6cm forwards, so that the does not call an
        # instant done due to a circular route (finish = start)
        self.start_position = (self.track_x[0] + np.cos(radian) * 0.06, 
                               self.track_y[0] + np.sin(radian) * 0.06, 
                               radian)




if __name__ == "__main__":
    print("Track.py is not executable.")
    print("This file manages the track.") 
