#12/02/26: My Favorite Places V1
from easygui import *

places = ["Japan", "Singapore", "China"]

#Ranked places output with the title number changing
while True:
    
    # The title number increases each time the output changes and Japan is the first place I'd like to visit
    i = 1
    msgbox(f"The place I would most like to visit is {places[0]}", title = f"Place {i} chosen:")
    
    # Singapore is the second place I'd like to visit
    i += 1
    msgbox(f"The second choice would be {places[1]}", title = f"Place {i} chosen:")
    
    # China is the third place I'd like to visit
    i += 1
    msgbox(f"The third choce for plaecs to visit is {places[2]}", title = f"Place {i} chosen:")
    break
    
    
