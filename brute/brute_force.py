# -*- coding: utf-8 -*-
import argparse
import time
from our_library import *

shapely.speedups.enable()


max_x=MAX_X
max_y=MAX_Y


NB_POINT_PER_SIDE =[96,48,96]
NN_Anchors=[3,4,5]


Anchor_scenarios=3

for i in range(3):
    N_Anchors=NN_Anchors[i]
    tics=NB_POINT_PER_SIDE[i]
    nb_anchors=N_Anchors
    print("Running brute force on tics=" + str(tics) + ", anchors=" + str(nb_anchors))

    # Param

    minAvgRA = 9999999999

    positions = all_positions(max_x, max_y, tics)
    anchors_list = list(combinations(positions, nb_anchors))

    start = time.process_time()
    for index, anchors in enumerate(tqdm(anchors_list)):
        l = getAllSubRegions(anchors_=anchors, max_x_=max_x, max_y_=max_y)
        res = getDisjointSubRegions(l)
        avgRA = getExpectation(res)
        if avgRA != 0:
            if minAvgRA > avgRA:
                minAvgRA = avgRA
                optimal_anchors = []
                for a in anchors:
                    optimal_anchors.append(a)
                optimal_areas = res
    end = time.process_time()

    
    drawNetwork(optimal_anchors,tics,nb_anchors,optimal_areas,algo_="brute" ,mode_="file")

    print("**Optimal Anchor Pos.:" + str(optimal_anchors), minAvgRA)
    print('Running Times : ' + str(round((end - start) / 60.0, 2)) + ' (min.)')

    f_res = open('./TXT/brutee.txt', 'a')
    f_res.write(str(optimal_anchors)+';'+str(minAvgRA)+';'+str(end - start)+';'+str(nb_anchors)+';'+str(tics)+'\n')
    f_res.close()
