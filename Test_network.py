#!/usr/bin/python

import os
import time
import sys

import src.Environment as Env
import src.SimpleNN as NN
import src.Feedback as Fb
from src.KI_Helper import KI_Helper as KIH
import src.Car as Car
import src.Parameters as params

########################################################################
#                                                                      #
#       Set example_network=True below to test an example network      #
#                                                                      #
########################################################################

def run(file, track_seed, reward_type, states_delay, track_settings, test_tracks_nb, visualize, realtime, parallel, no_print=False):
    nn = NN.SimpleNN.load(file)
    nb_states=int(round(nn.input_size/Car.Car.nb_sensors))
    if nn.output_size != 2:
      print("Error: Expect a neural network with two outputs!")
      os._exit(1)
    if nn.input_size % Car.Car.nb_sensors != 0 or nn.input_size < Car.Car.nb_sensors:
      print("Error: Expect a neural network with a multiple of seven inputs!")
      os._exit(1)
       
    if no_print == False:
        print("Starting simulation...")
    
        start = time.time()
    
    if parallel:
      ret = KIH.drive_parallel([nn], [track_seed+i*1000 for i in range(test_tracks_nb)], reward_type, nb_states, states_delay, track_settings, visualize)
    else:
      env = Env.Environment(visualize=visualize, realtime=realtime, reward_type=reward_type, nb_states=nb_states, states_delay=states_delay, track_settings=track_settings)
      ret = []
      if isinstance(track_seed, list): # Instead of a track_seed, a list of trackIDs is passed. Used in a visualized parallel training (called in parallel_drive() in KI_Helper.py).
          ret.extend(KIH.drive([nn], env, track_seed))
      else: # the trackIDs are generated individually with track_seed
          for i in range(test_tracks_nb):
            ret.extend(KIH.drive([nn], env, [track_seed+i*1000]))

    if no_print == False:
        KIH.parseResults(ret)
    
        print('Simulation wall time: %.1f s' % (time.time()-start))

    env.__del__()


#def bytes_conv(value):
#    return hex(value & 0xFF), hex(value >> 8)

########################################################################
#              Start Testing
########################################################################

if __name__ == "__main__":

    if len(sys.argv) != 2:
      print("Usage: "+sys.argv[0]+" model.pth")
      os._exit(0)

    track_settings = params.Track_properties() # min track width, max track width, ref num track points, var track points, min area, max area

    run(sys.argv[1], 
        track_seed = 8, 
        reward_type=Fb.Reward_type.ACHIEVED_DIST,
        states_delay=1,
        track_settings=track_settings,
        test_tracks_nb = 5,
        visualize = True,
        realtime = False,
        parallel = False)        


########################################################################
#             
########################################################################
