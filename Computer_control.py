#!/usr/bin/python

import time
from sortedcontainers import SortedDict

import src.Environment as env
from src.KI_Helper import KI_Helper as KIH
import src.Feedback as Fb


integral = 0

def my_pid(distance):
        Kp = 1 
        Ki = 0.5
        Kd = 0 # the most important
        dt = 0.001  # 1ms
        previous_error = 0
        error = distance
        global integral

        proportional_term = Kp * error

        integral = integral + (error * dt)
        integral_term = Ki * integral

        derivative_term = Kd * (error - previous_error) / dt

        adjusted_output = proportional_term + integral_term + derivative_term

        previous_error = error
        print(adjusted_output)

        return adjusted_output

def my_solution(distance):
    power_l = 0.6
    power_r = 0.6

    ##### insert your solution here ######


    
    adjusted_output = my_pid(distance)

    if distance > 0.08:
        power_l = -0.9 - adjusted_output
        power_r = 0.9 + adjusted_output
    if distance < -0.08:
        power_l = 0.9 + adjusted_output
        power_r = -0.9 - adjusted_output
    
    return power_l, power_r


def run(track_seed, reward_type, test_tracks_nb):
       
    env_obj = env.Environment(visualize=True, realtime=True, reward_type=reward_type)
    velocities = []
    ret = []
    
    print("Starting simulation...")
    for i in range(test_tracks_nb):
        trackID = track_seed+i*1000
        env_obj.next_track(trackID)
        results = SortedDict()
        
        start = time.time()
        while True:
            env_obj.limit()
            distance = env_obj.track_obj.compute_sensor_distance(env_obj.cars[0])

            ##### call of my_solution function ######

            power_l, power_r = my_solution(distance)

            #########################################

            state, done = env_obj.step((power_l, power_r), env_obj.cars[0])

            if done == True or env_obj.feedbacks[env_obj.cars[0]].is_stuck(env_obj, env_obj.cars[0]) == True:
                average_v = env_obj.cars[0].pos.average_v / env_obj.cars[0].pos.steps
                reward = env_obj.feedbacks[env_obj.cars[0]].get_reward(env_obj, env_obj.cars[0], done)
                #results.values()[:]
                results[0] = trackID, 'none', reward, env_obj.cars[0].pos.steps, done, average_v
                results = results.values()[:]
                ret.extend(results)
                break

        if done:
            velocities.append(average_v)

    KIH.parseResults(ret)
    
    print('Simulation wall time: %.1f s' % (time.time()-start))


#def bytes_conv(value):
#    return hex(value & 0xFF), hex(value >> 8)

########################################################################
#              Start Testing
########################################################################

if __name__ == "__main__":

    run(track_seed = 3, 
        reward_type=Fb.Reward_type.DISTANCE, 
        test_tracks_nb = 3)        


########################################################################
#             
########################################################################
