import sys
import itertools
from multiprocessing import Process, Queue, cpu_count
from random import choices, randint, random, sample
import time
from copy import deepcopy
import random
import math
import scipy
import our_library
from Tabu_FUNCTIONS import *
import argparse
from itertools import combinations, combinations_with_replacement
import xlsxwriter
import warnings



warnings.filterwarnings("ignore", category=DeprecationWarning) 

#getting the Arguments from the library 
#importing parameters
def Tabu(points,N_Anchors,MAX_IT,Gamma,col,worksheet,worksheet2, sol_list,scenario,scen,tl):
    #agent calss
    #Each agent indicates a solution which includes index,solution and Cost of that solution 
    class agent:
        def __init__(anchorobject,index ,sol,cost):
            anchorobject.index=index
            anchorobject.sol = sol
            anchorobject.cost=cost
  


    #Creating the different solutions
    
    #initializing the paramets 
    
    n_points=points
    #steps = 5######
    nb_anchors = N_Anchors
    #Max Iteration, Gamma ans_text is used to save in the text file 
    Max_iteration=MAX_IT
    

    ans_text=""
    max_x=MAX_X
    tics = MAX_X // (n_points - 1)
    nx, ny = ((MAX_X // tics)+1, (MAX_X // tics)+1)
    print("Running Tabu Search Algorithm on tics: " + str(tics) + " anchors: " + str(nb_anchors), " points: " + str(n_points) + " max iter: " + str(Max_iteration) + " scenario: " + str(nx)+"x"+str(ny), " gamma: " + str(Gamma))
    """Tabu Search Algorithm """
    #gr_size is the size of the grid points in all over the area
    #grids are stored in grids
    gr_size =0
 
    
    
    x = np.linspace(0, max_x, num = nx,dtype=int)
    y = np.linspace(0, max_x, num = ny)
    xv, yv = np.meshgrid(x, y)
    grids = np.column_stack((yv.ravel(),xv.ravel()))

    # Bound the grid sampling resolution to a reasonable range.
    # NOTE: np.max/np.min treat the 2nd positional arg as `axis`, which breaks for scalars.
    check_size = int(np.clip(n_points * 3 + 1, 81, 200))

    nx, ny = (check_size, check_size)
    x = np.linspace(0.1, max_x-0.1, num = nx)
    y = np.linspace(0.1, max_x-0.1, num = ny)
    xv, yv = np.meshgrid(x, y)
    grids_con = np.column_stack((yv.ravel(),xv.ravel()))
    grids_con = grids_con + np.random.normal(0, 0.01, size = grids_con.shape)
  
    gr_size = n_points * n_points   
   
    grid_distance=scipy.spatial.distance_matrix(grids,grids_con)

    grid_distance_orig=scipy.spatial.distance_matrix(grids,grids)

    areaof_point = (max_x*max_x)/(check_size*check_size)

    #Action list is the lsit of the available actions
    ActionList=list(CreatePermActionList(nb_anchors,Gamma))
    #The number of Actions that can be applied to a solution
    nAction=len(ActionList)
  
        # Random solution which is generated in the initial phase
        # Initialize high initial costs for comparison
    tcost=9999999
    t_cost2=9999999
    for i in range(200): 
            t_Sol=(sample(range(gr_size),nb_anchors))   
            t_cost=new_cost(t_Sol, grids, grids_con, grid_distance, grid_distance_orig, areaof_point) 
            
            if t_cost<tcost:
                Sol1=t_Sol
                tcost=t_cost

   # else: 
    Sol2 = []
    grids_help = [l.tolist() for l in grids]
    if scen%6!=0:
     for i in [l.tolist() for l in sol_list]:
              Sol2.append(grids_help.index(i))
    if Sol2 is not None and scen%6!=0:
     t_cost2=new_cost(Sol2, grids, grids_con, grid_distance, grid_distance_orig, areaof_point)
    
    if tcost<=t_cost2:
        Sol=Sol1
    else:
          Sol=Sol2  
    bestnewsol=Sol
    newsol=Sol
   

   
   
    TL=tl

    TC=[]
    TL_index=0

    bestnewsol_ActionIndex=0
    BestSol=agent(1,Sol,inf)
    bestagents = agent(1,Sol,inf)
    best=[]
   
    
    
    BestCost=[]
    #starting capturing the time of execution
    start=time.process_time()
    

    test_anchors=anchor_index(BestSol.sol,grids)

    #test =  [l.tolist() for l in optimal_anchors]
    print(test_anchors)

   
    #starting the iteration
    for it in range (Max_iteration):
         
        dice = np.random.binomial(1, 0.85)
        Jump = 1
        if dice == 0:
            Jump = np.random.choice(np.array(range(2,math.ceil(points/10 + 2))))
           
        accepted_solutions=[]
        #selected_chosen=[]
        #in each iteration bestnew sol is updated
        #in the case better approach is found
       
        bestnewsol=[]
        #choosing one of available combinitaion of the anchors                                   
        #Starting applying the action list on the chosen anchors
     
      
        jump=Jump
        print("iter"+str(it)+" Number of Points "+str(n_points)+" Jump: "+str(jump)+" Best: "+str(BestSol.cost)+" Current: " + str(bestagents.cost) )
        
        for i in range (nAction):
            
                
            newsol=DoAction(Sol,ActionList[i],gr_size,Gamma,jump) 
                  
            if((len(set(newsol)) == len(newsol))):
                    if(checking(newsol,TC)):      
                          
                          accepted_solutions.append(newsol)

                #geths the coordinates of the solution
            
                #Calculation of the cost of the of solution
        accepted_solutions=unique_checking(accepted_solutions)

#        accepted_solutions = sample(list(accepted_solutions), 15)
        bestnewsolـfitness=inf
        for ft in range (len (accepted_solutions)): 

            
            Cost=new_cost(accepted_solutions[ft], grids, grids_con, grid_distance, grid_distance_orig, areaof_point)    
            
          
            ActionIndex=i   
            t_agent=agent(i,accepted_solutions[ft],Cost)         
            # agents.append(t_agent)
            if (t_agent.cost<=bestnewsolـfitness):
                    
                    bestnewsolـfitness=(t_agent.cost)
                    #selected_chosen=anchor_tabu(accepted_solutions[ft])
                    bestnewsol=accepted_solutions[ft].copy()
                    bestnewsol_ActionIndex=ActionIndex
                    bestagents=agent(bestnewsol_ActionIndex ,bestnewsol,t_agent.cost)
             
        Sol=bestnewsol.copy()
        anch_tabu=Sol
        if (bestagents.cost<BestSol.cost):
                        BestSol=bestagents
                        best.append(bestagents)
                    
                  
        if(checking(anch_tabu,TC)):
 
            TC.append(anch_tabu)
            TL_index+=1
            if   TL_index==TL:
                TL_index=TL_index-1
              
                TC.pop(0)
        

                  

        BestCost.append(BestSol.cost)
    end=time.process_time()
    
    optimal_anchors=anchor_index(BestSol.sol,grids)


    optimal_anchors_list=[l.tolist() for l in optimal_anchors]
    print("Optimal anchors: " + str(optimal_anchors))
    #optimal area is used for draw network figure
    minAvgRA,optimal_areas=Shapely_Cost( optimal_anchors_list)
    drawNetwork(optimal_anchors,n_points,nb_anchors,optimal_areas,algo_="Tabu" ,mode_="file")       
    print('Runinig Time : ' + str(round((end - start) / 60.0, 2)) + ' (min.) '+str(round((end - start),2))+" Seconds "+"Cost ",minAvgRA)     
    for w in range (len(BestCost)):    
        worksheet.write(w,col+scenario*18, BestCost[w])
    
    areas_shapley = []

    for k in optimal_areas:
         areas_shapley.append(k.area)

    areas_shapley.sort()
    area_ours = eval_cost(BestSol.sol, grids, grids_con, grid_distance, grid_distance_orig, areaof_point)   
    our_evaluation=sum(np.multiply(area_ours,area_ours))/sum(area_ours)
    print("\nOptimal Anchors: ", optimal_anchors)
    print("Shapely cost: ", sum(np.multiply(areas_shapley,areas_shapley))/sum(areas_shapley))
    print("Our cost:", our_evaluation)

    print("sum(areas_shapley):",sum(areas_shapley))
    print("sum(area_ours):", sum(area_ours), "\n")


    #Saving the data in the res
    worksheet2.write(col,0+scenario*7, str(nb_anchors))
    worksheet2.write(col,1+scenario*7, str(n_points)+'*'+ str(n_points))
    worksheet2.write(col,2+scenario*7, str(end - start))
    worksheet2.write(col,3+scenario*7, str(optimal_anchors))
    worksheet2.write(col,4+scenario*7, str(minAvgRA))
    worksheet2.write(col,5+scenario*7,str(Max_iteration))
   
    #generating the text that is saved in the text file    
    ans_text="Opt_sol: "+str(optimal_anchors)+" Shapely cost: "+str(minAvgRA)+" Our Cost: "+str(our_evaluation)+" Duration: "+str(end - start)+" AN_Num: "+str(nb_anchors)+' points: '+str(n_points)+'\n'   
    #returning the text string 
    return ans_text,optimal_anchors
   