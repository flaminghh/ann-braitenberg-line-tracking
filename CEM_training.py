#!/usr/bin/python

import numpy as np
import scipy
import statistics
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import multiprocessing
from multiprocessing import Pool
import os
import sys
import time
import threading

import src.Environment as Env
import src.SimpleNN as NN
import src.Feedback as Fb
from src.KI_Helper import KI_Helper as KIH
import src.Car as Car
import src.Track as Track
import src.Parameters as params

max_rewards = []
min_rewards = []
mean_rewards = []
sigma = []
v_max = []
v_min = []
v_mean = []
completed = []
plot_lock = threading.Lock()

def getN(l, num):
  if len(l) < num:
    print("Error: l only contains",len(l),"elements,",num,"requested!")
    os._exit(1)
  ret = l[0:num]
  del l[0:num]
  return ret

def run(saveDir, loadDir, 
        parallel, realtime,
        network_size, layer_size, nb_states, states_delay,
        track_width, seed, all_trackIDs, 
        reward_type, pop_size, elite_size, nKeep, n_iterations, batch_size, slowdown, std_val=0.5,
        visualize=True, track_settings=params.Track_properties(), plot = True):
    """
    Trains a network with reinforcement learning using the CEM Agent.
    The network parameters are set by the following inputs:

        network_size: number of layers
        layer_size: number of neurons in a hidden layer
        nb_states: number of sensor groups which are the inputs
        track_width: width of generated track in m
        pop_size: number of random generated starting networks
        elite_size: percentage which defines the best networks with respect to their reward
        nKeep: number of best networks to keep between iterations
        n_iterations: number of traing iterations
        batch_size: Number of tracks on which a NN performs before it is evaluated
        slowdown: 1: sigma not descending, 0: sigma naturally descending
        saveDir: path of the saved trained model
        all_trackIDs: list with names of the used tracks
        track_generator_seed: track generation seed
        hold_track: 1 for same training track for all networks in a generation; 0 for different tracks
        reward_type: Use Fb.Reward_type.<...> to set the type of reward; There is VELOCITY, POSITION and TIME
    """
    
    global max_rewards
    global min_rewards
    global mean_rewards
    global sigma
    global v_max
    global v_min
    global v_mean
    global completed
    global plot_lock
    mean = None
    std = None
    iteration_start = 1
    if loadDir != None:
      if loadDir[-4:] == ".tmp": # checkpoint file
        state = np.loadtxt(loadDir).tolist()
        seed = int(round(state[0]))
        iteration_start = int(round(state[1]))
        network_size = int(round(state[2]))
        layer_size = int(round(state[3]))
        nb_states = int(round(state[4]))
        states_delay = int(round(state[5]))
        batch_size = int(round(state[6]))
        slowdown = int(round(state[7]))
        getN(state, 8)
        
        num_weights = NN.SimpleNN(0, network_size, nb_states*Car.Car.nb_sensors, layer_size).getNumWeights()
        mean = np.array(getN(state, num_weights))
        std = np.array(getN(state, num_weights))
        max_rewards  = getN(state, iteration_start-1)
        min_rewards  = getN(state, iteration_start-1)
        mean_rewards = getN(state, iteration_start-1)
        sigma = getN(state, iteration_start-1)
        v_max = getN(state, iteration_start-1)
        v_min = getN(state, iteration_start-1)
        v_mean = getN(state, iteration_start-1)
        completed = getN(state, iteration_start-1)
        if len(state) != 0:
          print("Error: state still contains",len(state),"elements!")
          os._exit(1)
      else: # stored NN
        print("Continuing training from given Network: Using weights as mean values for first iteration")
        nn = NN.SimpleNN.load(loadDir)
        mean = nn.getWeights()
        std_val = std_val*0.5 # good reslt with 0.25 after one iteration
        if network_size != nn.n_layers:
          print("Warning: Number of network layers from file (",nn.n_layers,") does not match configured network size (",network_size,"). Using ",nn.n_layers)
          network_size = nn.n_layers
        if layer_size != nn.hidden_size:
          print("Warning: Size of hidden layers from file (",nn.hidden_size,") does not match configured layer size (",layer_size,"). Using ",nn.hidden_size)
          layer_size = nn.hidden_size
        if nb_states*Car.Car.nb_sensors != nn.input_size:
          print("Warning: Size of first layer from file (",nn.input_size,") does not match configured number of states (",nb_states*Car.Car.nb_sensors,"). Using ",nb_states*Car.Car.nb_sensors)
          nb_states = int(round(nn.hidden_size/Car.Car.nb_sensors))
        if nn.output_size != 2:
          print("Error: Expect a neural network with two outputs!")
          os._exit(1)
        if nn.input_size % Car.Car.nb_sensors != 0 or nn.input_size < Car.Car.nb_sensors:
          print("Error: Expect a neural network with a multiple of seven inputs!")
          os._exit(1)
          
    start = time.time()
        
    if not parallel:
      env = Env.Environment(visualize=visualize, realtime=realtime, width=track_width, reward_type=reward_type, nb_states=nb_states, states_delay=states_delay, nb_cars=pop_size, track_settings=track_settings)
    nns = [NN.SimpleNN(seed=0, n_layers=network_size, input_size=int(nb_states*Car.Car.nb_sensors), hidden_size=layer_size) for i in range(pop_size)]

    try:
      if std == None:
        std  = np.full(nns[0].getNumWeights(), std_val)
    except:
      pass
    try:
      if mean == None:
        mean = np.full(nns[0].getNumWeights(), 0.0)
    except:
      pass
    n_elite = max(2, int(pop_size * elite_size))

    elite_idxs = []
    for iteration in range(iteration_start, n_iterations + 1):
        print()
        print()
        print('#################### Iteration Nr. ' + str(iteration))
        rand = np.random.default_rng(seed+iteration*1000)
        
        for i,nn in enumerate(nns):
          if i not in elite_idxs[-nKeep:]:
            nn.setWeights(rand.normal(mean, std, nn.getNumWeights()))

        trackIDs = [track[0] for track in all_trackIDs[(iteration-1)*batch_size:iteration*batch_size]]

        if parallel and iteration == 1:
            ret = KIH.drive_parallel(nns, trackIDs, reward_type, nb_states, states_delay, track_settings, visualize, realtime, file=None, old_trackIDs=None)
        elif parallel:
            old_trackIDs = [track[0] for track in all_trackIDs[(iteration-2)*batch_size:(iteration-1)*batch_size]]
            ret = KIH.drive_parallel(nns, trackIDs, reward_type, nb_states, states_delay, track_settings, visualize, realtime, saveDir, old_trackIDs)
        else:
            ret = KIH.drive(nns, env, trackIDs) #trackID, nnID, reward, steps, done, average_v
            
        # ret: [trackID, nnID, reward, steps, done, v_mean]  order: track0 with nn0, track0 with nn1, ... track1 with nn0...
        
        all_tracks_reward = [] # per nn
        all_tracks_v_mean = [] # per nn
        for i in range(pop_size):
            res = ret[i::pop_size]
            all_tracks_reward.append(sum([x[2] for x in res])/pop_size)
            all_tracks_v_mean.append(sum([x[5] for x in res])/batch_size)
        
        sorted_idxs = np.array(all_tracks_reward).argsort()
        elite_idxs = sorted_idxs[-n_elite:]
        print("Best networks: ",elite_idxs)
        
        with plot_lock:
            elite_weights = [nns[i].getWeights() for i in elite_idxs]
            mean = np.mean(elite_weights, 0)
            std_new = np.std(elite_weights, 0)
            std = std*(slowdown) + std_new*(1-slowdown)
            max_rewards.append(max(all_tracks_reward))
            min_rewards.append(min(all_tracks_reward))
            mean_rewards.append(statistics.mean(all_tracks_reward))
            sigma.append(np.mean(std))

            v_max.append(max(all_tracks_v_mean))
            v_min.append(min(all_tracks_v_mean))
            v_mean.append(np.mean(all_tracks_v_mean))

            count_done = 0
            for _, _, _, _, done, _ in ret:
                if done:
                    count_done += 1
            completed.append(count_done/len(ret))
        
        # For debugging:
        #print("Weights: ")
        #for i in elite_idxs:
        #  print("  ",nns[i].getWeights()[0])
        #print("Mean: ",mean[0])
        #print("Std: ",std[0])

        # Save:
        state = [seed, iteration+1, network_size, layer_size, nb_states, states_delay, batch_size, slowdown]
        state.extend(mean)
        state.extend(std)
        state.extend(max_rewards)
        state.extend(min_rewards)
        state.extend(mean_rewards)
        state.extend(sigma)
        state.extend(v_max)
        state.extend(v_min)
        state.extend(v_mean)
        state.extend(completed)
        np.savetxt(saveDir+".tmp", state)
        nns[elite_idxs[-1]].save(saveDir)
        
        KIH.parseResults(ret)

        print('########## Iteration results ##########')
        print('Mean reward: %.2f' % np.mean(all_tracks_reward))
        print("Sigma: ", sigma[-1])
        print("#######################################")
        print()
        
        single_plot(0)
        plt.savefig("plot.png")
        
    print('Simulation wall time: %.1f s' % (time.time()-start))
    
    weightsPerIteration = pop_size*batch_size*nns[0].getNumWeights()
    processingPower = [it*weightsPerIteration for it in range(len(max_rewards))]
    [[a,b],pcov] = scipy.optimize.curve_fit(lambda x,a,b: a*(1-np.exp(-x/b)),  processingPower,  max_rewards)
    print("")
    print("Training quality:")
    print("=================")
    print("Computed weights per iteration =",weightsPerIteration)
    print("Asymptote =",a)
    print("Processing power for 0.63 of max =",b)
    print("STD =",np.sum(np.sqrt(np.diag(pcov))))


def single_plot(i):
    global fig
    global ax
    global max_rewards
    global min_rewards
    global mean_rewards
    global sigma
    global v_max
    global v_min
    global v_mean
    global completed
    global plot_lock

    with plot_lock:
        ax[0].clear()
        x_plot = [n+1 for n,s in enumerate(max_rewards)]
        ax[0].plot(x_plot, max_rewards, label='Best reward')
        ax[0].plot(x_plot, mean_rewards, label='Mean reward')
        ax[0].plot(x_plot, min_rewards, label='Worst reward')
        ax[0].legend()
        ax[0].grid(True)

        ax[1].clear()
        ax[1].plot(x_plot, v_max, label='Highest velocity')
        ax[1].plot(x_plot, v_mean, label='Mean velocity')
        ax[1].plot(x_plot, v_min, label='Lowest velocity')
        ax[1].legend()
        ax[1].grid(True)

        ax[2].clear()
        ax[2].plot(x_plot, sigma, label='Sigma')
        ax[2].plot(x_plot, completed, label='tracks completed')
        ax[2].legend()
        ax[2].grid(True)

        plt.xlim(1)
    
def display_plot(plot):
    global fig
    global ax

    fig = plt.figure()

    ax = []
    ax.append(fig.add_subplot(2,1,1))
    ax.append(fig.add_subplot(2,2,3))
    ax.append(fig.add_subplot(2,2,4))
    plt.xlabel('Episode')
    plt.ylabel('Reward')

    if plot:        
      def dummy(i):
        pass
      ani = animation.FuncAnimation(fig, dummy, interval=500)
      plt.show()

########################################################################
#              Start Training
########################################################################

def generate_track(track_ID, track_settings):
    import matplotlib
    matplotlib.use('Agg')
    track_obj = Track.Track(track_settings)
    track_obj.next_track(track_ID, width=0)

def printUsage():
    print("Usage: "+sys.argv[0]+" [--option]*")
    print("Options:")
    print("  --help                    print this text")
    print("  --save=<dir>              set filename for saving")
    print("  --load=<dir>              set filename for loading")
    print("  --layers=X                set number of layers")
    print("  --hidden_size=X           set number of neurons in hidden layers")
    print("  --states=X                set number of states")
    print("  --delay=X                 set state delay to number of steps")
    print("  --pop=X                   set number of populations")
    print("  --elite_frac=X.X          set fraction of elite set")
    print("  --iters=X                 set number of iterations")
    print("  --batch=X                 set batch size")
    print("  --slowdown=X.X            set sigma slowdown 0(no effect) to 1(fixed sigma)")
    print("  --keep=X                  set n best NNs keep for next iteration")
    print("  --plot=True/False         enable/disable plot window")
    print("  --visualize=True/False    enable/disable car on track visualization")

if __name__ == "__main__":
    network_size = 4 # 2
    layer_size = 256 #32 shoud be increased.
    nb_states = 1
    states_delay = 50
    pop_size = 5 # 50 should be reduced
    elite_size = 0.9 # 0.1 should be increased
    iternumb = 50
    batch_size = 20 # 10 increased.
    slowdown = 0.5 # slowdown for sigma between 0(no effect) and 1(no decrease of sigma)
    nKeep = 2 # keep the best n networks in next iteration
    
    plot = True
    visualize = False
    parallel  = True # setting this to true shows only one Car/NN per iteration
    realtime  = False

    track_seed = 3

    # Track properties:
    track_settings = params.Track_properties() # min track width, max track width, ref num track points, var track points, min area, max area
    
    saveDir = ""
    loadDir = None

    for i,arg in enumerate(sys.argv):
      if i==0:
        continue
      if arg[0:2] == "--":
        if arg[2:] == "help":
          printUsage()
          os._exit(0)
        key,val = arg[2:].split('=')
        if key == "save":
          saveDir = val
        elif key == "load":
          loadDir = val
        elif key == "layers":
          network_size = int(val)
        elif key == "hidden_size":
          layer_size = int(val)
        elif key == "states":
          nb_states = int(val)
        elif key == "delay":
          states_delay = int(val)
        elif key == "pop":
          pop_size = int(val)
        elif key == "elite_frac":
          elite_size = float(val)
        elif key == "iters":
          iternumb = int(val)
        elif key == "batch":
          batch_size = int(val)
        elif key == "slowdown":
          slowdown = float(val)
        elif key == "keep":
          nKeep = int(val)
        elif key == "plot":
          if val == 'False':
            plot = False
        elif key == "visualize":
          if val == 'False':
            visualize = False
        else:
          print("Unkown argument:",key,"- Execute",sys.argv[0],"--help to get an argument list")
          os._exit(1)
      else:
        printUsage()
        os._exit(1)
        
    if saveDir == "":
      saveDir = 'models/model' + '_net_'       + str(network_size) \
                               + '_layer_'     + str(layer_size)   \
                               + '_states_'    + str(nb_states)    \
                               + '_delay_'     + str(states_delay) \
                               + '_pop_'       + str(pop_size)     \
                               + '_elite_'     + str(elite_size)   \
                               + '_ite_'       + str(iternumb)     \
                               + '_batch_'     + str(batch_size)   \
                               + '_slowdown_'  + str(slowdown)     \
                               + '_keep_'      + str(nKeep)
      saveDir = saveDir.replace('.','_')
      saveDir += '.pth'
      
    counter = 1
    splitDir = saveDir.split('.')
    while os.path.lexists(saveDir) or os.path.lexists(saveDir+".tmp"):
      saveDir = splitDir[0]+"_n"+str(counter)+'.'+'.'.join(splitDir[1:])
      counter+=1
    
    if loadDir != None and not os.path.isfile(loadDir):
      print("File ",loadDir," does not exist!")
      os._exit(1)

    print("Trained net will be saved in",saveDir)
    print("Checkpoints will be saved in",saveDir+".tmp")

    print("Preparing training: Generating",iternumb*batch_size,"tracks...")
    all_trackIDs = []
    for i in range(iternumb):
        all_trackIDs.extend([[track_seed+i*1000 + b, track_settings] for b in range(batch_size)])
    with Pool(min(64,multiprocessing.cpu_count())) as p:
        p.starmap(generate_track, all_trackIDs)
        p.close()
        p.join()
    print("...done")
        
    vis_thread = threading.Thread(target=run, args=(saveDir, loadDir, 
        parallel, realtime,
        network_size, layer_size, nb_states, states_delay,
        0, 1, all_trackIDs, # track width, seed, track_seed
        Fb.Reward_type.ACHIEVED_DIST, pop_size, elite_size, nKeep, iternumb,
        batch_size, slowdown, 0.5, visualize, track_settings, plot))
    vis_thread.start()

    display_plot(plot)
    vis_thread.join()

    print("Training done. Result saved in ",saveDir)

########################################################################
#             
########################################################################


