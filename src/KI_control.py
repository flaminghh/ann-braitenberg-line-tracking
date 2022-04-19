
import src.Environment as Env


class KI_control:
    def __init__(self, nn):
        self.nn = nn
        
    def track(self, reward_type, nb_states, states_delay, trackID, nnID, visualize, track_obj):
        env = Env.Environment(visualize=visualize, realtime=False, reward_type=reward_type, nb_states=nb_states, states_delay=states_delay)
        env.track_obj = track_obj
        car = env.cars[0]
        feedback = env.feedbacks[car]
        car.reset(env.track_obj.start_position)
        feedback.reset(env, car, env.track_obj.start_position)
        while True:
          env.limit()
          ret = self.step(env, car, feedback)
          if ret is not None:
            ep, steps, done, avg = ret
            return trackID, nnID, ep, steps, done, avg

    def step(self, env, car, feedback):
        """
        KI controlled driving in a loop until car is stuck or track is completed
        """

        _, done = env.step(self.nn(feedback.get_states(env)), car)

        if done or feedback.is_stuck(env, car):
            average_v = car.pos.average_v/car.pos.steps
            reward = feedback.get_reward(env, car, done)
            return reward, car.pos.steps, done, average_v
        
        return None

if __name__ == "__main__":
    print("KI_control.py is not executable.")
    print("This file contains the class KI_control which lets an ANN controleld car drive in the environment.") 
