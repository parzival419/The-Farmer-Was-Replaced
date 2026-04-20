def farm_cycle(pumpkin_goal):
    carrot_reserve = 0
    world = get_world_size()
    half = world // 2
    going_east = True

    while num_items(Items.Pumpkin) < pumpkin_goal:
        x, y = get_pos_x(), get_pos_y()

        if get_ground_type() == Grounds.Grassland:
            till()

        if x >= half and y >= half:
            if get_entity_type() != Entities.Pumpkin:
                if can_harvest():
                    harvest()
                plant(Entities.Pumpkin)
            else:
                if can_harvest():
                    if carrot_reserve >= 2:
                        harvest()
                        carrot_reserve -= 2
        else:
            if get_entity_type() != Entities.Carrot:
                if can_harvest():
                    harvest()
                plant(Entities.Carrot)
            else:
                if can_harvest():
                    harvest()
                    carrot_reserve += 1

        x = get_pos_x()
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

    return num_items(Items.Pumpkin)
