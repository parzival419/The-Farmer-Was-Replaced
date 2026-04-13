world = get_world_size()
going_east = True
plants = [Entities.Bush, Entities.Grass, Entities.Carrot]
while True:
    if get_ground_type() == Grounds.Grassland:
        till()
    if can_harvest():
        harvest()

    x, y = get_pos_x(), get_pos_y()    

    plant(plants[(x + y) % 3])

    # Serpentine movement    
    if going_east:
        if x == world - 1:
            move(North)
            going_east = False
        else:
            move(East)
    else:
        if x == 0:
            move(North)
            going_east = True
        else:
            move(West)
