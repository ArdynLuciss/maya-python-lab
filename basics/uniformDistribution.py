import maya.cmds as cmds
import random

for i in range(100):

    size = random.uniform(1, 3)

    rock = cmds.polySphere(
        radius=size,
        subdivisionsX=4,
        subdivisionsY=4
    )[0]

    x = random.uniform(-20, 20)
    z = random.uniform(-20, 20)

    cmds.move(x, 0, z, rock)