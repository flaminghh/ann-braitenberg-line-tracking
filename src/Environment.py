import pygame
from pygame.locals import *
import os
import threading

import src.GMW as GMW
import src.FrameLimiter as FrameLimiter
import src.Track as Track
import src.Car as Car
import src.Feedback as Feedback

class Environment():

    car_time_step = 103.0/100000.0 # 1.03ms; 970 Hz
    simulation_freq = 1.0/car_time_step
    
    '''
    Summarizes the simulated environment of track and car.
    Track and car are created during the initialization.
    The three methods step() and next_track() are sufficient for control.

    transfer parameters: 
        visualize: Use 1 or True for Visualization, 
                   use 0 or False for no visualization and quicker simulation
        width: Track width in m; if no parameter is given the with will be random
    '''
    def __init__(self, visualize=True, realtime=True, width=0, reward_type = Feedback.Reward_type.ACHIEVED_DIST, nb_states = 1, states_delay=1, nb_cars = 1, track_settings=None):
        self.max_nb_tracks = 1000000000
        self.nb_states = nb_states

        self.visualize = visualize
        self.track_width = width

        # only initialization; to use these you need to call self.next_track()
        self.track_obj = Track.Track(track_settings)
        self.cars = [Car.Car() for i in range(nb_cars)]
        self.feedbacks = {}
        for car in self.cars:
          self.feedbacks[car] = Feedback.Feedback(car, reward_type, states_delay)

        self.clock = pygame.time.Clock()
        self.clock_sim = pygame.time.Clock()
        self.fps = 60
        self.screen = 0
        self.set_bg = False

        self.power_l=0
        self.power_r=0
        self.new_track = False

        self.COLOR_BLACK = (0,0,0)

        self.lock = threading.Lock()
        if (self.visualize):
            self.stop_thread = False
            self.vis_thread = threading.Thread(target=self.init_visualization, args=(lambda : self.stop_thread, ))
            self.vis_thread.start()

        # configuration:
        
        self.fps_lim = FrameLimiter.FrameLimiter(self.fps)
        if realtime and visualize: # ignore realtime if not visualizing
          self.sim_lim = FrameLimiter.FrameLimiter(self.simulation_freq)
        else:
          self.sim_lim = FrameLimiter.FrameLimiter(0)
        self.gmw_render_usage = GMW.GMW(4)
        self.gmw_sim_fps = GMW.GMW(4)
        self.gmw_sim_usage = GMW.GMW(4)
        
    def __del__(self):
        if self.visualize:
            self.stop_thread = True
            self.vis_thread.join()
        pygame.display.quit()
        pygame.quit()
    
    def limit(self):
        self.sim_lim()
    
    def step(self, action, car):
        '''
        Simulates the next time step of only one car depending on the action

        action: A tuple which gives the percentage voltage for left and right motor in the interval [-1,1]
        returns the new sensor states, the reward and done
        '''
        
        car.update(action, self.car_time_step)
        state, done = self.feedbacks[car].state_update(self, car)
        return state, done


    def next_track(self, track_ID, width = 0):
        '''
        Sets the environment and all cars in the initial situation.
        Returns the initial sensor states which is equal for all cars.
        '''

        with self.lock:
            if track_ID == 0: # loads institut track with track_ID = 0
                self.track_obj.load_institut_track()
            else:
                self.track_obj.next_track(track_ID, width)

            if self.visualize:
                self.set_bg = True

        for car,feedback in self.feedbacks.items():
          car.reset(self.track_obj.start_position)
          feedback.reset(self, car, self.track_obj.start_position)

        return self.feedbacks[self.cars[0]].get_states(self)

    def init_visualization(self, stop):
        pygame.init()
        pygame.display.set_caption("A-Cute Car NN simulation")
        self.screen = pygame.display.set_mode(self.track_obj.screen_size, HWSURFACE | DOUBLEBUF | RESIZABLE)
        self.font = pygame.font.SysFont("Arial", 30)
        if self.visualize:
            self.visualization(stop)

    def render(self):
        '''
        Draws the track, car and sensor state on the pygame screen.
        Updates the pygame screen
        '''
        if self.set_bg == True:
            self.track_obj.scale_bg_picture()
            self.set_bg = False

        self.screen.fill((255, 255, 255))

        # draw track and car on screen:
        self.track_obj.display_track(self.screen)


        #i=0
        #while i < max((self.track_obj.area_width, self.track_obj.area_height)):
        #    pygame.draw.line(self.screen, (200, 200, 200), (i*self.car_obj.scale,0), (i*self.car_obj.scale, 4000), 1)
        #    pygame.draw.line(self.screen, (200, 200, 200), (0,i*self.car_obj.scale), (4000, i*self.car_obj.scale), 1)
        #    i += 0.2
        
        for car in self.cars:
          car.draw_car_on_screen(self.screen, self.track_obj.scale)
        # draw sensor states on screen:
        if len(self.cars) == 1:
          self.track_obj.draw_sensor_status(self.screen, self.cars[0].sensor_state)
        
        # draw FPS
        fps = int(self.fps_lim.getFPS())
        render_usage = self.gmw_render_usage(int(self.fps_lim.getUsage()*100))
        speed = self.gmw_sim_fps(int(self.sim_lim.getFPS()*100/self.simulation_freq))
        usage = self.gmw_sim_usage(int(self.sim_lim.getUsage()*100))
        fps_str = "FPS: "+        "{:02d}".format(fps)+ \
                  " (Usage: "+    "{:02d}".format(render_usage)+"%)  " \
                  "Sim speed: "+  "{:02d}".format(speed)+"% (Usage: " \
                                  "{:02d}".format(usage)+"%)"
        img = self.font.render(fps_str, True,  self.COLOR_BLACK)
        self.screen.blit(img, (self.track_obj.screen_size[0] - 760, 1))
        
        pygame.display.update()

    def visualization(self, stop):
        '''
        Calls render() with 60 FPS. Runs simultaneously to the main thread.
        '''
        while self.set_bg == False:
            continue
        while 1:
            self.fps_lim()
            self.handle_pygame_events()
            self.render()
            if stop():
                break

    def handle_pygame_events(self):
        if pygame.event.peek():
            for new_event in pygame.event.get():
                if new_event.type == pygame.QUIT:
                    pygame.quit()
                    os._exit(0)
                elif new_event.type == pygame.VIDEORESIZE:
                    self.track_obj.screen_size = (new_event.w, new_event.h)
                    with self.lock:
                        self.set_bg = True
                elif new_event.type == pygame.KEYDOWN:
                    if new_event.key == ord('o'):
                        self.power_l = 1.0
                    if new_event.key == ord('k'):
                        self.power_l = 0.7
                    if new_event.key == ord('m'):
                        self.power_l = -1.0
                    if new_event.key == ord('q'):
                        self.power_r = 1.0
                    if new_event.key == ord('a'):
                        self.power_r = 0.7
                    if new_event.key == ord('y'):
                        self.power_r = -1.0
                    if new_event.key == ord('n'):
                        self.new_track = True
                    if new_event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        os._exit(0)
                elif new_event.type == pygame.KEYUP:
                    if new_event.key == ord('o'):
                        self.power_l = 0.0
                    if new_event.key == ord('k'):
                        self.power_l = 0.0
                    if new_event.key == ord('m'):
                        self.power_l = 0.0
                    if new_event.key == ord('q'):
                        self.power_r = 0.0
                    if new_event.key == ord('a'):
                        self.power_r = 0.0
                    if new_event.key == ord('y'):
                        self.power_r = 0.0

if __name__ == "__main__":
    print("Environment.py is not executable.")
    print("This file combines track and car and administrates the simulated environment.")



        
