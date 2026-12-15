import maya.cmds as cmds
import random


for i in range (10):
    
    rock = cmds.polySphere(
        
        subdivisionsX=4 , 
        subdivisionsY=4 , 
        
    )
    
    cmds.polyBevel3(rock, segments=3, offset=0.1)

    x = random.uniform(-20,20)
    z = random.uniform(-20, 20)
    size = random.uniform(0.3,3)


    cmds.move(x , 0 ,   z , rock)
    
""" 

This is code that added a new concept such as 

how to use loops to generate multiple instances using loops in this code I used


- for i in range (10): 


to generate 10 instances called ' i ' 

For my code to work, I added the mesh that I need to use in this example 
- cmds.polySphere <-- create new mesh (3Dsphere) 

this sphere, I applied subdiv on the X and Y axes

    rock = cmds.polySphere(
        
        subdivisionsX=4 , 
        subdivisionsY=4 , 
        
    )
     
the next when is optional but if you want to add bevel to your mesh it is 
cmds.polBevel3(meshName, segments=?, offset=?) <== ? = your values or input 



"""