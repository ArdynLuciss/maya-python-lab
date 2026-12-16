import maya.cmds as cmds
import random


"""
in this case you can duplicate any meshs you added
in the scenc note that "tree_1" is your mesh name 
that you want to scattered " """

for i in range(70):
    
    tree = cmds.duplicate("tree_1")[0] 
    


    x = random.uniform(-30, 30)
    z = random.uniform(-30, 30)
    size = random.uniform(0.3, 2)

    cmds.move(x, 2.9, z, tree)
    
    
    # tree here can be your name of choice it is variable that holds your mesh info.