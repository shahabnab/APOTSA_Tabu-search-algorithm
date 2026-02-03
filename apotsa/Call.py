from tabu import *
import os 
import xlsxwriter

#initializing, specifying the number of anchors
#maximum number of iterations 
#Gamma is the number of anchors that you can change the place
#The dimensions that are based on the comparing paper
NB_POINT_PER_SIDE = [3,5,9,17,33,97]
len_points=len(NB_POINT_PER_SIDE)
#The number of the Anchors equalts to the N_Anchors


#the Maximum of itteration per scenario
MAX_ITER=[20,20,20,20,30,30]
Number_of_anchors=3#indicating the number of scenarios
Anchor_scenarios=3#number of anchor scenarios means it continues for more Anchor_scenarios
#if Number_of_anchors=3 and Anchor_scenarios=3 it means we will get the results for anchors 3,4 and 5
#the length of tabu
TL=10
col=0

#specifying the excel files to Best cost captures the value of the algorithm in each iteration.
#res keeps the items of the running scenario such as 
# Gamma Dimension, Best Placement, Expected Areas and number of itterations 
#In the BestCost.xlsx file the best of each iteration is saved
workbook=xlsxwriter.Workbook('BestCost.xlsx')
worksheet = workbook.add_worksheet()
#In res.xlsx the best of results including the best solution,duration and expected area is saved  
workbook2=xlsxwriter.Workbook('res.xlsx')
worksheet2 = workbook2.add_worksheet()
#Startting calling Tabu Search Algorithm for different Scenarios 
#Saving the results as text
text_ans=""
#Starting the algorithm for different scenarios:
f_res = open('./TXT/Tabu.txt', 'r')
#List of solutions
sol_list = []
for j in range (2):
    N_Anchors=Number_of_anchors-1
    for i in range(len(NB_POINT_PER_SIDE)*Anchor_scenarios):
            
            col=col+1 
            if(i%len_points==0):#
             N_Anchors=N_Anchors+1 
            #Gamma can be initialized by 2,3, N_Anchors
            Gamma= 2
            str=""
            #In each scenario the NB_POINT_PER_SIDE of that scanario, max iteration and Gamma is called
            NB_POINT_PER_SIDE_it=NB_POINT_PER_SIDE[i%len_points]
            str,coordinates = Tabu(NB_POINT_PER_SIDE_it,N_Anchors,MAX_ITER[i%len_points],Gamma,col,worksheet,worksheet2, sol_list,j,i,TL)
            
            sol_list = coordinates
            text_ans=text_ans+str
        #########################
        #Open the Text File and Saving in it.
            f_res = open('./TXT/Tabu.txt', 'w')
            f_res.writelines(text_ans)    
            f_res.close()
        #########################
        #Closing the workbooks 
workbook.close()
workbook2.close()
