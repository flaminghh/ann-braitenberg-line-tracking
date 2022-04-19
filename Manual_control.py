#!/usr/bin/python

import time

import src.Environment as env

########################################################################
#                                                                      #
#     Press 'o','k' to turn right and 'q','a' to turn left.            #
#     With 'y' and 'm' the car drives backwards.                       #
#     Press n for a new Track.                                         #
#                                                                      #
########################################################################

def run(track_seed):

    env_obj = env.Environment(visualize=True, realtime=True)
    for i in range(100000000):
        env_obj.next_track(track_seed+i*1000)

        while env_obj.power_l == 0 and env_obj.power_r == 0:
            time.sleep(0.1)
        start = time.time()
        while True:
            env_obj.limit()
            state, done = env_obj.step((env_obj.power_l, env_obj.power_r), env_obj.cars[0])

            if done == True:
                average_v = env_obj.cars[0].pos.average_v / env_obj.cars[0].pos.steps
                reward = env_obj.feedbacks[env_obj.cars[0]].get_reward(env_obj, env_obj.cars[0], done)
                
                print("")
                print('#### Track results ####')
                print('Track completed in %.1f s' % (time.time()-start), "(%.0f steps)" % env_obj.cars[0].pos.steps)
                print('Average velocity: %.3f m/s' % average_v)
                print('Reward:', int(reward))
                print("#######################")
                print()
                
                break
                
            if env_obj.new_track == True:
                env_obj.new_track = False
                break
                
if __name__ == "__main__":
    run(track_seed=3)
