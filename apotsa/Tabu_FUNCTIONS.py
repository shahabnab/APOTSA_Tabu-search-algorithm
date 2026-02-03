import sys
import itertools
import random
from multiprocessing import Process, Queue, cpu_count
from random import choices, randint, random, sample
import time
from copy import deepcopy
import random
import numpy.linalg as LA
from our_library import *
import argparse
from itertools import combinations, combinations_with_replacement
from scipy.spatial import ConvexHull
#import alphashape
#List of functions that are used in Tabu Search Algorithm

#creating possible solutions 
def CreatePermActionList(n,Gamma):
       #List of Actions that can be used to find a new solution 
        #Gamma is the maximum of the combinition
        arr=range(0, n)
        ActionList=[]
       
        A=[]
        B=[]      
        for combination in itertools.combinations(arr, Gamma):
          A.append(combination)
        B=[p for p in itertools.product(range(0, 5), repeat=Gamma)]
        del B[0]
         
        for i in range (len(A)):
           for j in range (len(B)): 
            ActionList.append(A[i]+B[j])
   
        return ActionList
#this function is used to calculate the residence area using shapely
def Shapely_Cost(anchors):
        l = getAllSubRegions(anchors)
        res = getDisjointSubRegions(l)
        avgRA = getExpectation(res)
        return avgRA,res


# moves i1th anchor toward upward by jump steps        
def DoUp(p,i1,grid_size,jump):
        step=sqrt(grid_size)
        q=p.copy()
        if(p[i1]+step*(jump)<grid_size):
         q[i1]= int(p[i1]+step*jump)
        else:
            q[i1]=int((((p[i1])%step))+(step)*(step-1))
        return q

# moves i1th anchor toward downward by jump steps 
def DoDown(p,i1,grid_size,jump):
        step=sqrt(grid_size)
        q=p.copy()
        if(p[i1]-(step*jump)>0):
         q[i1]= int(p[i1]-(step*jump))
        else:
          q[i1]=int(((p[i1])%step))
        if (p[i1]<=step):
            q[i1]=int(p[i1]) 
        return q
# moves i1th anchor toward left by jump steps 
def DoLeft(p,i1,grid_size,jump):
        step=sqrt(grid_size)
        q=p.copy()
        if((((p[i1])%step)-jump))>=0:
         q[i1]= int(p[i1]-jump)
        else: 
         
         q[i1]=int(floor((p[i1])/step)*step)
       
            
        return q

# moves i1th anchor toward right by jump steps 
def DoRight(p,i1,grid_size,jump):
        step=sqrt(grid_size)
        q=p.copy()
        if(((p[i1]%step)+jump<step)):
         q[i1]= int(p[i1]+(jump))
        else:
         #q[i1]=int(p[i1]+step-(p[i1],step))
         q[i1]=int((floor((p[i1])/step)+1)*step-1)
      
        return q

def anchor_index(sol,grids):
        check=[]
        for i in range (size(sol)):
            check.append( (grids[sol[i]]))
        return check
        ############################
#based on the given action this function generates new solution
def DoAction(sol,a,grid_size,Gamma,jump):
        #Gamma=int(len(a)/2)
        q=sol.copy()
        for j in range(Gamma,(2*Gamma)):
        
    
            if  (a[j]==1):
                # up
                q=DoUp(q,a[j-Gamma],grid_size,jump)
            if  (a[j]==2):
                # Down
                q=DoDown(q,a[j-Gamma],grid_size,jump)   
            if  (a[j]==3):
                    q=DoLeft(q,a[j-Gamma],grid_size,jump)
            if  (a[j]==4):
                    q=DoRight(q,a[j-Gamma],grid_size,jump)
                 
        return q        


def anchor_tabu(t_agent):
                    ans=[]
                    ans=list(combinations(list(t_agent),2))
                    return ans



def checking(sol, TC):
    sol=sort(sol)  
    if TC is []:
          return True
    for i in TC:
          i=sort(i)
          if (i==sol).all():
                return False
    return True      
    
def dist(grids):
        n= len(grids)
        ans=zeros((n,n))
        for i in range(n):
                for j in range(n):
                        ans[i,j]= sqrt((grids[j][0]-grids[i][0])**2 + (grids[j][1]-grids[i][1])**2)
                       
        return ans

#returns all the residence sections created using descretisation
def eval_cost(sol, grids, grids_con, grid_distance, grid_distance_orig, areaof_point):
        B=get_all_pairs(list(sol))
        n_circles=len(B)
        neighbours=zeros((len(grids_con),n_circles))
        for i in range(len(grids_con)):
                j=0
                while  (j <n_circles):
                        C1=B[j][0]
                        C2=B[j][1]
                        
                        c1_p = grid_distance[C1,i]
                        c2_p = grid_distance[C2,i]
                        c1_c2 = grid_distance_orig[C1,C2]

                        if C1 < C2:
                                
                                if ((c1_p <= c2_p) & (c2_p<=c1_c2)):
                        
                                        neighbours[i,j]=1  
                                j+=1
                                C1=B[j][0]
                                C2=B[j][1]
                                if ((c1_p<=c1_c2) & (c2_p > c1_c2)):
                        
                                        neighbours[i,j]=1  
                                j+=1

                        else:
                                if ((c1_p < c2_p) & (c2_p<=c1_c2)):
                        
                                        neighbours[i,j]=1  
                                j+=1
                               
                                C1=B[j][0]
                                C2=B[j][1]
                                if ((c1_p<=c1_c2) & (c2_p > c1_c2)):
                                        neighbours[i,j]=1  
                                j+=1

                        
                
                        


        CC_val, CC_index = np.unique(neighbours, axis=0, return_inverse = True)
        
        b = []
       
        for i in np.unique(CC_index):
             pairs = np.array(grids_con)[np.where(CC_index == i)[0]]
             b.append(areaof_point * len(pairs))
        
        b.sort()

        return b



def new_cost(sol, grids, grids_con, grid_distance, grid_distance_orig, areaof_point):
        B=get_all_pairs(list(sol))
        n_circles=len(B)
        neighbours=zeros((len(grids_con),n_circles))
        for i in range(len(grids_con)):
                j=0
                while  (j <n_circles):
                        C1=B[j][0]
                        C2=B[j][1]
                        
                        c1_p = grid_distance[C1,i]
                        c2_p = grid_distance[C2,i]
                        c1_c2 = grid_distance_orig[C1,C2]

                        if C1 < C2:
                                if ((c1_p <= c2_p) & (c2_p<=c1_c2)):
                                        neighbours[i,j]=1  
                                j+=1
                                C1=B[j][0]
                                C2=B[j][1]
                                if ((c1_p<=c1_c2) & (c2_p > c1_c2)):
                        
                                        neighbours[i,j]=1  
                                j+=1

                        else:
                                if ((c1_p < c2_p) & (c2_p<=c1_c2)):
                        
                                        neighbours[i,j]=1  
                                j+=1
                               
                                C1=B[j][0]
                                C2=B[j][1]
                                if ((c1_p<=c1_c2) & (c2_p > c1_c2)):
                                        neighbours[i,j]=1  
                                j+=1

                        
                
                        

        CC_val, CC_index = np.unique(neighbours, axis=0, return_inverse = True)
        
        b = []
       
        for i in np.unique(CC_index):
             pairs = np.array(grids_con)[np.where(CC_index == i)[0]]
             b.append(areaof_point * len(pairs))
        a=0
        for m in b:
                a+=m*m 
        
        return a / np.sum(b)



def get_all_pairs(arr):
    n = len(arr)
    pairs = []

    for i in range(n):
        for j in range(i+1, n):
            pairs.append((arr[i], arr[j]))
            pairs.append((arr[i], arr[j]))
            pairs.append((arr[j], arr[i]))
            pairs.append((arr[j], arr[i]))
            

    return pairs 

def unique_checking(sol): 
        sorted_array = np.array([sorted(row) for row in sol])
        unique_values = set(tuple(row) for row in sorted_array)
        combined_array = np.array([list(row) for row in unique_values])
        return   combined_array 