assets = [
    'sulley_001',
    'stadium_b_grp',
    'office',
    'stadium_tmp'
]

#Write a generic function that removes the last part of an asset name after the last underscore (_), if one exists.


    
def removeLastPartAfterUnderscore(assets):
    
    
    for x in range (len(assets)):
            
        if "_" in assets[x]:
                
            name_fix = assets[x].split("_")
            name_fix.pop()
            connect_str = ("_").join(name_fix)
            print(connect_str)
        
        elif "_"  not in assets[x]:
            
            print(assets[x])
        
        
        
        
assets = [
    'sulley_001',
    'stadium_b_grp',
    'office',
    'stadium_tmp'
]

removeLastPartAfterUnderscore(assets)