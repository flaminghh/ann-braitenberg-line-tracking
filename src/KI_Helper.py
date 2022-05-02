import os
from sortedcontainers import SortedDict
import multiprocessing
from multiprocessing import Pool

import src.Environment as Env
import src.Car as Car
import src.Track as Track

from src.KI_control import KI_control

class KI_Helper:
    def __init__(self):
      pass

    @staticmethod
    def drive_parallel(nns, trackIDs, reward_type, nb_states, states_delay, track_settings, visualize, realtime, file, old_trackIDs): # returns [trackID, nnID, reward, steps, done, v_mean]  order: track0 with nn0, track0 with nn1, ... track1 with nn0...
        parameters = []
        
        for trackID in trackIDs:
          track_obj = Track.Track(track_settings)
          track_obj.next_track(trackID, width=0)
          for nnID,nn in enumerate(nns):
            ki = KI_control(nn)
            parameters.append([ki, reward_type, nb_states, states_delay, trackID, nnID, False, track_obj])

        with Pool(multiprocessing.cpu_count()) as p:
          if file != None and visualize == True:
            from Test_network import run
            param = [file, old_trackIDs, reward_type, states_delay, track_settings, 1, visualize, realtime, False, True]
            p.starmap_async(run, [param])
          results = p.starmap(KI_control.track, parameters)
          p.close()
          p.join()
          return results
        
    @staticmethod
    def drive(nns, env, trackIDs):
        """
        This function executes the simulation of a complete track with all cars in parallel
        """
        if len(nns) != len(env.cars):
            print("Error: Need one NN per Car, so",len(env.cars))
            os._exit(1)

        all_results = []
        for trackID in trackIDs:
            env.next_track(trackID)
            kis = []
            for nn in nns:
                kis.append(KI_control(nn))
           
            results = SortedDict() # (reward, steps, done, average_v)
            while len(results) != len(nns):
                env.limit()
                for i,ki in enumerate(kis):
                    if i not in results:
                      ret = ki.step(env, env.cars[i], env.feedbacks[env.cars[i]])
                      if ret is not None:
                        results[i] = trackID, i, *ret #(reward, steps, done, average_v)
            all_results.append(results.values()[:])
        results = []
        for i in range(len(all_results)):
            results.extend(all_results[i])
        return results

    @staticmethod
    def parseResults(res, output=True):
        h = Env.Environment.car_time_step
        rewards = []
        velocities = []   
        for trackID, nnID, reward, steps, done, average_v in res:
            print("Track %6s" % trackID," NN %3s" % nnID,"completed? %5s" % str(done)," in {:8.4f}".format(h*steps), "s (%7s steps)" % steps, "(V_mean: %.4f" % average_v," m/s, Reward: {:16.6f}".format(reward),")")
            if done:
                velocities.append(average_v)
            rewards.append(reward)

            
        if len(res) > 1:
          if len(velocities) > 0:
              average_v = sum(velocities)/len(velocities)
          else:
              average_v = 0.0

          completed = len(velocities)/len(res)*100
          quality = completed * average_v / Car.Car().max_v # scaled from 0 to 100
          print("")
          print('########## Combined results ##########')
          print('%.2f' % completed, '% tracks completed')
          print('Average velocity: %.3f m/s' % average_v)
          print('Achieved speed: %.2f' % quality, "% of Vmax")
          print('######################################')
          print("")
