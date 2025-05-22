import numpy as np
from enum import Enum

import src.Helper as helper

class Feedback:
    def __init__(self, car, reward_type, states_delay=1):
        """
        The Feedback class identifies the sensor status changes due to the movement of the car
        and computes a reward to evaluate the action.

        reward_type: 0 for delta x,y reward; 1 for velocity reward
        """
        self.varies = 0.05

        self.reward_type = reward_type
        self.states_delay = states_delay

        self.motor_threshold = car.threshold/car.u_bat # car doesn't move with less power
        self.min_nb_steps = 20

        self.negative_reward = -1

        self.m_to_mm = 1000
        self.one_mm = 0.001

        self.abort_not_moving = 1.5 # seconds until abortion due to no movement
        self.abort_distance = 0.3 # 5cm off track: abortion
        self.abort_no_progress = 5000 # steps until abortion due to no progess; highest steps needed during testing with track_pts_steps=10: 1700
        self.abort_rotating = 3*(2*np.pi) # abortion after 3 full rotations
        self.abort_time = 0 # its calculated before the first use in is_stuck

    def calc_rew_DISTANCE(self, env, car, distance, v):
    # Distance to the center of track reward
        if distance <= env.track_obj.track_width/2:
            reward = 10
        # Velocity reward
        reward += 1 - ((v / car.max_v) - 1) ** 2
        return reward
    
    def state_update(self, env, car):
        self.done = False
        reward = 0
        current_reward_this_step = 0

        self.set_new_states(env, car)

        if self.sensor_init == 0 and self.sum_states(env) > 0:
            self.sensor_init = self.sum_states(env)

        if (car.pos.x <= env.track_obj.track_x[-1] + self.varies and car.pos.x >= env.track_obj.track_x[-1] - self.varies) and (
            car.pos.y <= env.track_obj.track_y[-1] + self.varies and car.pos.y >= env.track_obj.track_y[-1] - self.varies) and (
            self.steps > self.min_nb_steps):
            self.done = True
        self.steps = self.steps + 1

        # Countinuously determined reward types
        # Examples:
        if self.reward_type == Reward_type.DISTANCE:
            current_reward_this_step = self.calc_rew_DISTANCE(env, car, abs(env.track_obj.compute_sensor_distance(car)), car.pos.v_now)

        if self.reward_type == Reward_type.SENSOR:
            if self.sum_states(env) == 0:
            # This condition means all sensors are off the track. we apply  a penalty which is negative here.
                if self.steps > 10:  # Example: Apply penalty after 10 steps
                    current_reward_this_step -= 20
    
            if self.get_states(env)[0] == 0: # zero means off track. penalty applied.
                current_reward_this_step -= 0.5  # Apply a penalty

        # if self.reward_type == Reward_type.ACHIEVED_DIST:
        #     if (abs(car.pos.x - car.pos.x_old)) == 0: # if the car is moving or not
        #         current_reward_this_step -= 1



        # if (abs(car.u_l)) < self.motor_threshold  ## If the car is also not moving much (e.g., speed is very low)
        #         if car.pos.v_now < 0.01 * car.max_v:  # Check if speed is less than 1% of max speed
        #             current_reward_this_step -= 0.2 



        # if (env.track_obj.track_width > 0 ) : # holds the width of the current track in meters (doesn't matter...)
        #     current_reward_this_step += 1
            
        # if (car.width): 
        #     env.track_obj.compute_sensor_distance(car)
            
        #     car.pos.v_now / car.max_v

        #     car.pos.steps

        #     self.sensor_init

        #     env.car_time_step
            
        self.reward +=  current_reward_this_step # TODO

        return self.get_states(env), self.done

    def get_reward(self, env, car, done):
        # accumulated reward:
        # reward = self.reward / env.car_time_step
        
        # single reward
        # reward = ...
        
        reward = 1.0 # TODO

        self.determine_max_reward(env)
        return reward / self.max_reward


    def determine_max_reward(self, env):
        # Idealised: Car drives always with v_max --> Acceleration in the beginning and breaking during turns neglected 
        track_dist = helper.total_distance(env.track_obj.track_x, env.track_obj.track_y)
        absolute_min_steps = int((track_dist / env.cars[0].max_v) / env.car_time_step + 1)
        
        self.max_reward = 1.0 # TODO


    def reset(self, env, car, start_position):
        self.states = [[0] * car.nb_sensors] * (((env.nb_states - 1) * self.states_delay) + 1)
        self.steps = 0
        self.sensor_init = 0

        self.off_track_distance = 0
        self.step_cnt_not_moving = 0
        self.step_cnt_no_progress = 0
        self.track_index = 0
        self.dtheta = 0

        self.reward = 0
                    
        # Set the initial sensor states:
        for i in range(env.nb_states): # multiple execution to set current and previous states
            self.set_new_states(env, car)

    def set_new_states(self, env, car):
        sensor_pos = car.get_sensor_pos()
        current_state = [0] * car.nb_sensors
        #sensor_pos, area_width, area_height in m; rgbarray index in mm 
        for i in range(car.nb_sensors):
            if sensor_pos[i][0] > env.track_obj.area_width-self.one_mm or sensor_pos[i][0] < 0 or sensor_pos[i][1] > \
                env.track_obj.area_height-self.one_mm or sensor_pos[i][1] < 0:
                current_state[i] = 0
                car.sensor_state[i] = 0
            elif(env.track_obj.rgbarray[int(sensor_pos[i][0] * self.m_to_mm), int(sensor_pos[i][1] * self.m_to_mm)] == (255, 255, 255)).all():
                current_state[i] = 0
                car.sensor_state[i] = 0
            elif (env.track_obj.rgbarray[int(sensor_pos[i][0] * self.m_to_mm), int(sensor_pos[i][1] * self.m_to_mm)] == (255, 0, 0)).all():
                current_state[i] = 1
                car.sensor_state[i] = 1
                self.done = True
                #print(done)
            else:
                current_state[i] = 1
                car.sensor_state[i] = 1
        
        self.states.pop(0)
        self.states.append(current_state)
        return car.sensor_state

    def get_states(self, env):
        state = []
        for i in self.states[::self.states_delay]:
            state += i
        return state

    def sum_states(self, env):
        return sum(self.get_states(env))

    def is_stuck(self, env, car):
        """
        Checks if abort conditions are fulfilled to save time on failed attempts.
        """
        # off track
        if sum(self.get_states(env)) == 0:
            dx = car.pos.x - car.pos.x_old
            dy = car.pos.y - car.pos.y_old
            self.off_track_distance += np.sqrt(dx ** 2 + dy ** 2)
            if self.off_track_distance >= self.abort_distance: 
                #print('off track')
                return True
        else:
            self.off_track_distance = 0

        # not moving
        if car.pos.v_l < 0.01 and car.pos.v_r < 0.01:
            self.step_cnt_not_moving += env.car_time_step
            if self.step_cnt_not_moving >= self.abort_not_moving: 
                #print('not moving')
                return True
        else:
            self.step_cnt_not_moving = 0

        # no progress on track (e.g. turning on a spot)
        point, i = car.get_closest_point_center(env.track_obj)
        
        if i <= self.track_index:
            self.step_cnt_no_progress += 1
            if self.step_cnt_no_progress > self.abort_no_progress:
                #print('no progress on track')
                return True
        else:
            self.track_index = i
            self.step_cnt_no_progress = 0

        # rotating
        self.dtheta += car.pos.theta - car.pos.theta_old
        if abs(self.dtheta) > self.abort_rotating:
            #print('rotating on track')
            return True

        # too slow (t>track_dist/(v_max*0.25))
        if car.pos.steps <= 1:
            self.abort_time = helper.total_distance(env.track_obj.track_x, env.track_obj.track_y)/(car.max_v*0.25)
        if car.pos.steps*env.car_time_step > self.abort_time:
            #print('too slow')
            return True

        return False

class Reward_type(Enum):
    DISTANCE = 1
    ACHIEVED_DIST = 2
    SENSOR = 3
