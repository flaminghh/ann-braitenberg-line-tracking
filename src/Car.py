import numpy as np

import src.Car_graphics as Car_graphics


class Car:
    nb_sensors = 7
    
    '''
    Manages the simulated car: Stores the car settings and has methods to calculate 
    the wheel velocities depending on an action and the car dynamics.
    '''
    def __init__(self):
        
        # settings set by measure:
        self.u_bat = 5.13 #V # applied battery voltage  -----------const
        self.L = 0.380 #H # motor inductance  -----------const
        self.R = 0.749 #Ohm # motor resistance  -----------const
        # Kb = 1/Kv -> Kv: motor velocity constant unit: rad/Vs
        self.Kb_l = 0.2817 #Vs/rad # back EMF constant left  -----------const
        self.Kb_r = 0.2817 #Vs/rad # back EMF constant right  -----------const
        self.Kt_l = self.Kb_l #Vs/rad # torque constant left  -----------const
        self.Kt_r = self.Kb_r #Vs/rad # torque constant right  -----------const
        self.damping = 0.05 #Nms/rad # all viscous damping  -----------const
        self.N = 1 # transmission ratio between motor and wheel -----------const
        self.threshold = 3 #V # threshold voltage: any closer voltage to 0 doesn't activate the engine

        # settings: #all in m
        self.length = 0.155  # total car length -----------const
        self.width = 0.08  # total car width  -----------const
        self.wheel_length = 0.069  # wheel diameter  -----------const
        self.radius = self.wheel_length * 0.5  # wheel radius  -----------const
        self.wheel_width = 0.026 # width of one wheel  -----------const
        self.wheelbase = 0.111 # distance of wheel centers  -----------const
        self.axle_pos = 0.0235 # distance between vehicle center and axle position -----------const
        self.sensor_lenght = 0.005 # distance between car front edge and the sensor position  -----------const
        self.sensor_distance = 0.0095 # distance between two sensors  -----------const
        self.focus = 0.036  # distance between mass center position and wheel axle center in m  -----------const

        self.mass_c = 0.387 #Kg  # mass of car corpus (without wheels)  -----------const /car mass was 387
        self.mass_w = 0.015 #Kg  # mass of one wheel  -----------  /const car mass was 15
        self.mass = self.mass_c + self.mass_w * 2  # total mass  -----------const
        self.inertia_c = self.mass * ((self.length) ** 2 + (
                    self.width) ** 2) / 12  # moment of inertia of the vehicle corpus with respect to 
                    # the vertical axis through the centert -----------const
        self.inertia_w = 0.5 * self.mass_w * (self.radius) ** 2  # moment of inertia of a wheel with 
                    # respect to the wheel axis -----------const
        self.inertia_m = (self.inertia_w + (self.mass_w * (self.wheel_width) ** 2) / 12 + 
                    np.sqrt((self.axle_pos) ** 2 + (self.wheelbase * 0.5) ** 2)
                   * self.mass_w)  
                    # moment of inertia of a wheel with respect to the vertical axis through the car center -----------const
        self.inertia = (self.inertia_c + self.mass_c * (self.axle_pos) ** 2 + 2 * self.mass_w * 
                        (self.wheelbase * 0.5) ** 2 + 2 * self.inertia_m)

        self.graphics = Car_graphics.Car_graphics()

        # self.static_friction = 0.8  #  -----------const
        # self.slide_friction = 0.5  # -----------const
        # self.gravity = 9.81  # m/s^2  -----------const
        
        # Approach to calculate: tau = 0 -> N * Kt * I = damping * v / radius
        self.max_v = self.u_bat * self.radius / \
                    (self.N * 0.5 * (self.Kb_l + self.Kb_r)   +   (  self.R * self.damping / 
                                                                    (self.N * 0.5 * (self.Kt_l + self.Kt_r))
                                                                  )
                    ) # 0.4268 m/s : highest velocity with current settings -----------const
                    
        #print("Max velocity according to physical model: "+str(self.max_v))


        # variables:        
        self.i_l = 0  # motor current left
        self.i_r = 0  # motor current right
        self.tau_l = 0  # motor torque left
        self.tau_r = 0  # motor torque right
        self.u_l = 0  # motor voltage left
        self.u_r= 0  # motor voltage right
        

        self.pos = Pos((0,0,0))

        self.set_sensor_positions()
        self.sensor_state = self.nb_sensors * [0]

        self.track_index = 0
        

    def reset(self, start_pos):
        '''
        resets the car and the car dynamics into initial position
        '''
        self.i_l = 0
        self.i_r = 0
        self.tau_l = 0
        self.tau_r = 0
        self.pos = Pos(start_pos)
        self.set_sensor_positions()

        self.track_index = 0
        

    def get_sensor_pos(self):
        '''
        returns sensor positions as a tuple
        '''
        return (
        self.sensor_pos1, self.sensor_pos2, self.sensor_pos3, self.sensor_pos4, self.sensor_pos5, self.sensor_pos6,
        self.sensor_pos7)


    def draw_car_on_screen(self, screen, scale):
        '''
        draws the car depending on its scaled size and current position on the screen
        '''
        self.graphics.draw(screen, self, scale)

    def get_closest_point_sensor(self, track, complete_check = False):
        return self.get_closest_track_point(track, *self.get_sensor_pos()[3], complete_check)
    
    def get_closest_point_center(self, track, complete_check = False):
        return self.get_closest_track_point(track, self.pos.x, self.pos.y, complete_check)

    def get_closest_track_point(self, track, pos_x, pos_y, complete_check = False):
        '''
        returns the closest track point to the given reference point.

        self.track_index is the index of the closest track point from last iteration
        '''
        # complete_check == False: a rough check in the region of the last closest position 
        track_pts_nb = int(track.n_bspline / 5) # 20% before and after track index
        track_pts_steps = int(track_pts_nb / 10) # checking every 10th point roughly

        if complete_check == True: # whole track is checked roughly
            track_pts_nb = int(track.n_bspline/2) # in range(-track_pts_nb, track_pts_nb) --> whole track
            track_pts_steps = int(track.n_bspline/50 - 1)
            self.track_index = int(track.n_bspline/2) # set to the mid, so every point is in range of track_points_nb

        dist = [] # dist of checked track point to refernce point
        track_index_of_dist = [] # index of checked track point in track_x, track_y

        # Rough check if a more distant route point is closer than the most recent one
        for i in range(-track_pts_nb, track_pts_nb, track_pts_steps):
            if self.track_index+i < len(track.track_x) and self.track_index+i >= 0: # check if desired compared point is still a track_point (e.g. 100 after track_index is not behind finish line and therefore not existent)
                dist.append(np.sqrt((pos_x - track.track_x[self.track_index+i])**2 +
                                    (pos_y - track.track_y[self.track_index+i])**2))
            else:
                dist.append(100000) # high dist if out of range
            track_index_of_dist.append(self.track_index+i)
        index_min = min(range(len(dist)), key=dist.__getitem__) # returns the index of dist at which the distance is minimum
        closest = dist[index_min] # minimum distance as value
        self.track_index = track_index_of_dist[index_min] # new closest index of track_x, track_y

        # Check, if subsequent track points are closer than the one found in the rough check
        while True:
            if self.track_index+1 < len(track.track_x):
                dist = np.sqrt((pos_x - track.track_x[self.track_index+1])**2 +
                               (pos_y - track.track_y[self.track_index+1])**2)
                if dist < closest:
                    closest = dist
                    self.track_index += 1
                else:
                    break
            else:
                break


        # Check, if previous track points are closer than the one found in rough check
        while True:
            if self.track_index-1 >= 0:
                dist = np.sqrt((pos_x - track.track_x[self.track_index-1])**2 +
                               (pos_y - track.track_y[self.track_index-1])**2)
                if dist < closest:
                    closest = dist
                    self.track_index -= 1
                else:
                    break
            else:
                break

        return (track.track_x[self.track_index], track.track_y[self.track_index]), self.track_index

    def set_effective_voltage(self):
        '''
        translates the input voltage from an interval [-1, 1] into the effective applied motor voltages
        '''
        if self.u_l > 1:
            self.u_l = 1
        elif self.u_l < -1:
            self.u_l = -1

        if self.u_r > 1:
            self.u_r = 1
        elif self.u_r < -1:
            self.u_r = -1

        self.u_l = self.u_l * self.u_bat
        self.u_r = self.u_r * self.u_bat

        # added a threshold value to adapt the behavior to the behavior of the real vehicle
        if self.u_l <= self.threshold and self.u_l >= -self.threshold:
            self.u_l = 0
        if self.u_r <= self.threshold and self.u_r >= -self.threshold:
            self.u_r = 0

    def voltage_to_torque(self, time):
        '''
        calculate left and right motor torque from the effective motor voltages
        '''
        self.i_l = (self.u_l + self.L * self.i_l / time - self.Kb_l * self.N * self.pos.v_l / (
                    self.radius)) / (self.R + self.L / time)
        self.i_r = (self.u_r + self.L * self.i_r / time - self.Kb_r * self.N * self.pos.v_r / (
                    self.radius)) / (self.R + self.L / time)
        self.tau_l = self.N * self.Kt_l * self.i_l - self.damping * self.pos.v_l / (
                    self.radius)
        self.tau_r = self.N * self.Kt_r * self.i_r - self.damping * self.pos.v_r / (
                    self.radius)

    def power(self, time): 
        '''
        calculates the left and right wheel velocity from left and right motor torque
        '''
        w = ((((self.tau_r - self.tau_l) * (self.wheelbase * 0.5) / (self.radius)) + (
                    self.inertia_w * 2 * (self.wheelbase * 0.5) ** 2 / (
                        self.radius) ** 2 + self.inertia) * self.pos.omega / time)
             / ((self.inertia_w * 2 * (self.wheelbase * 0.5) ** 2 / (
                            self.radius) ** 2 + self.inertia) / time + self.mass_c * self.focus * self.pos.v))
        v = ((self.tau_l + self.tau_r) * time / (
                    (self.mass + 2 * self.inertia_w / (self.radius) ** 2) * (
                        self.radius)) +
             self.mass_c * self.focus * self.pos.omega ** 2 * time / (
                         self.mass + 2 * self.inertia_w / (self.radius) ** 2) + self.pos.v)

        self.pos.omega = ((((self.tau_r - self.tau_l) * (self.wheelbase * 0.5) / (
                    self.radius)) + (self.inertia_w * 2 * (self.wheelbase * 0.5) ** 2 / (
                    self.radius) ** 2 + self.inertia) * self.pos.omega / time)
                          / ((self.inertia_w * 2 * (self.wheelbase * 0.5) ** 2 / (
                            self.radius) ** 2 + self.inertia) / time + self.mass_c * self.focus * v))
        self.pos.v = (((self.tau_l + self.tau_r) / (
                    (self.mass + 2 * self.inertia_w / (self.radius) ** 2) * (
                        self.radius)) +
                       self.mass_c * self.focus * w ** 2 / (self.mass + 2 * self.inertia_w / (
                            self.radius) ** 2)) * time + self.pos.v)

        if abs(self.pos.omega) < 0.0001:
            self.pos.omega = 0

        self.pos.v_l = (self.pos.v - self.pos.omega * self.wheelbase * 0.5)
        self.pos.v_r = (self.pos.v + self.pos.omega * self.wheelbase * 0.5)

    def set_sensor_positions(self):
        '''
        calculates sensor positions depending on the current car position in the environment
        '''
        self.sensor_pos1 = self.pos.translate(-self.sensor_distance * 3,
                                              self.length * 0.5 - self.sensor_lenght - self.axle_pos)  # front left
        self.sensor_pos2 = self.pos.translate(-self.sensor_distance * 2, self.length * 0.5 - self.sensor_lenght - self.axle_pos)
        self.sensor_pos3 = self.pos.translate(-self.sensor_distance * 1, self.length * 0.5 - self.sensor_lenght - self.axle_pos)
        self.sensor_pos4 = self.pos.translate(self.sensor_distance * 0, self.length * 0.5 - self.sensor_lenght - self.axle_pos)
        self.sensor_pos5 = self.pos.translate(self.sensor_distance * 1, self.length * 0.5 - self.sensor_lenght - self.axle_pos)
        self.sensor_pos6 = self.pos.translate(self.sensor_distance * 2, self.length * 0.5 - self.sensor_lenght - self.axle_pos)
        self.sensor_pos7 = self.pos.translate(self.sensor_distance * 3,
                                              self.length * 0.5 - self.sensor_lenght - self.axle_pos)  # front right

    def update(self, power, time):
        '''
        updates the car dynamics by calling the respective functions
        '''
        self.u_l, self.u_r = power[0], power[1]
        self.set_effective_voltage()
        self.voltage_to_torque(time)
        self.power(time)
        self.pos.diffdrive(time, self.wheelbase, self.axle_pos)
        self.set_sensor_positions()

        self.pos.steps += 1
        self.pos.v_now = np.sqrt((self.pos.x-self.pos.x_old)**2 + (self.pos.y-self.pos.y_old)**2) / time
        self.pos.average_v += self.pos.v_now

class Pos:
    '''
    Manages the car position in the environment. 
    Its method calculates the new car position from the wheel velocities.
    '''
    def __init__(self, start_pos):
        self.v_l = 0#init_vl # velocity left wheel
        self.v_r = 0#init_vr # velocity right wheel
        self.x, self.y, self.theta = start_pos # x, y position; theta is orientation
        self.x_old, self.y_old, self.theta_old = self.x, self.y, self.theta

        self.v = 0 # linear velocity
        self.omega = 0 # angular velocity
        self.v_now = 0 # v used in Feedback

        self.average_v = 0
        self.steps = 0


    def diffdrive(self, t, l, axle_pos):
        """
        computes the updated car position and orientation from the wheel velocities and elapsed time
        """
        self.x_old, self.y_old, self.theta_old = self.x, self.y, self.theta
        # straight line
        if (self.v_l == self.v_r):
            self.x = self.x + self.v_l * t * np.cos(self.theta)
            self.y = self.y + self.v_l * t * np.sin(self.theta)
        # circular motion
        else:
            # calculate the radius
            R = l/2.0 * ((self.v_l + self.v_r) / (self.v_l - self.v_r))
            # computing center of curvature
            ICC_x = self.x - R * np.sin(self.theta)
            ICC_y = self.y + R * np.cos(self.theta)
            # compute the angular velocity
            omega = (self.v_l - self.v_r) / l
            # computing angle change
            dtheta = omega * t
            # forward kinematics for differential drive
            self.x = np.cos(dtheta)*(self.x-ICC_x) - np.sin(dtheta)*(self.y-ICC_y) + ICC_x
            self.y = np.sin(dtheta)*(self.x-ICC_x) + np.cos(dtheta)*(self.y-ICC_y) + ICC_y

            self.theta = self.theta + dtheta


    def translate(self, front, side):
        """
        Input: Front: x-shift from car center
               Side:  y-shift from car center
               -> regarding the car coordinate system
        Output: x,y coordinates in the environmental coordinate system
        """
        x, y, theta = self.x, self.y, self.theta
        direction = (np.cos(theta), np.sin(theta))
        return ((x + side * direction[0] - front * direction[1]), (y + front * direction[0] + side * direction[1]))

    if __name__ == "__main__":
        print("Car.py is not executable.")
        print("Car.py manages the car and calculate its new position.")
