from dataclasses import dataclass

@dataclass
class Track_properties:
    min_track_width = 0.01 # in m
    max_track_width = 0.15 # in m
    ref_num_track_points = 15 # referential number of track points
    var_track_points = 5 # variance of the possible track points
    min_area_width = 1 # in m
    max_area_width = 3 # in m
    min_area_height = 1 # in m
    max_area_height = 3 # in m
