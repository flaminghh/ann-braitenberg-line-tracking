#!/usr/bin/python

import time
from sortedcontainers import SortedDict

import src.Environment as env
from src.KI_Helper import KI_Helper as KIH
import src.Feedback as Fb

def my_solution(distance):
    # power_l = 0.6
    # power_r = 0.6
    print(distance)
    # if distance > 0 :
    #     power_r = abs(distance) * 1000
    #     power_l = 0.6
    # elif distance<0 :
    #     power_l= abs(distance) * 1000
    #     power_r = 0.6
    # else:
    #     power_r=0.6
    #     power_l=0.6
    power_r= distance * 10 + 0.8
    power_l= 0.8 - distance * 10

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

            ##### insert your solution function here ######

            power_l, power_r = my_solution(distance)

            ###############################################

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
