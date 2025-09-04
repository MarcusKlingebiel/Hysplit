#pysplitenv

import pysplit
import os
from datetime import datetime


def hysplit_trajectories(year, month, hour, lat,lon,height, run_hours, hysplit_working = '/Users/marcusklingebiel/hysplit/working/', output_dir='/Users/marcusklingebiel/Documents/Projects/19_Dropsonde_stability/hysplit_output/', met_data_dir = '/Users/marcusklingebiel/Documents/Projects/19_Dropsonde_stability/hysplit_input/'):

    pysplit.generate_bulktraj(
        basename='traj_', 
        hysplit_working=hysplit_working,
        output_dir=output_dir,
        meteo_dir='/Users/marcusklingebiel/Documents/Projects/19_Dropsonde_stability/metdata/',
        years=[year],
        months=[month],
        #days=[1],
        hours=[hour],
        coordinates=(lat, lon),
        altitudes=[height],
        run=run_hours,
        hysplit = hysplit_working + 'hyts_std'
    )


# Example:
# hysplit_trajectories(
#     2022, 4, 12,  # year, month, hour
#     59, 5,            # lat, lon
#     500,              # height in meters AGL
#     -24               # runtime (backward 24h)
# )