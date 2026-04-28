# ============================================================
#							Main
#
# 							
# ============================================================


clear()
import functions
import movement
import planting

world = get_world_size()
quarter = world / 4
WATER_THRESHOLD = 0.3
going_east = True

while True:
	stage = functions.get_stage(quarter)
	functions.try_upgrades()
	functions.prep_soil()
	x, y = get_pos_x(), get_pos_y()
	functions.water(WATER_THRESHOLD)
	functions.cure()
	functions.fertilize()
	functions.do_harvest()
	planting.do_plant(stage, x, y, quarter)
	going_east = movement.move_drone(going_east, world)
	
# ============================================================
#							functions
#
# 							
# ============================================================


# ============================================================
# 							SUNFLOWER HELPERS
# ============================================================

# We need to track the max petals across all sunflowers
# so we only harvest the highest petal count for 8x bonus
def get_max_petals(quarter):
	max_petals = 0
	# We scan by checking current tile — the main loop handles movement
	# so we just read what we can see right now
	if get_entity_type() == Entities.Sunflower:
		petals = measure()
		if petals > max_petals:
			max_petals = petals
	return max_petals

def should_harvest_sunflower():
	if get_entity_type() != Entities.Sunflower:
		return False
	if not can_harvest():
		return False
	# Only harvest if this sunflower has the max petals (15)
	# This guarantees we always get the 8x bonus
	# 15 is the maximum possible petal count
	if measure() == 15:
		return True
	# If no 15 petal sunflower exists, harvest any ready sunflower
	# to keep power flowing rather than waiting forever
	if num_items(Items.Power) < 10:     # Running low on power — harvest anything
		return True
	return False

# ============================================================
# 						CORE HELPERS
# ============================================================

def can_afford(target):
	cost = get_cost(target)
	if cost == None:
		return False
	for item in cost:
		if num_items(item) < cost[item]:
			return False
	return True

def attempt_unlock(target):
	if can_afford(target):
		unlock(target)
		return True
	return False

def get_stage(quarter):
	pumpkin_count = num_items(Items.Pumpkin)
	if pumpkin_count >= 512000:
		attempt_unlock(Unlocks.Expand)
		return 3
	elif num_items(Items.Carrot) >= 6412500:     
		return 3
	elif num_items(Items.Wood) >= 500:
		return 2
	elif num_items(Items.Hay) >= 200:
		return 1
	else:
		return 0

def try_upgrades():
	attempt_unlock(Unlocks.Speed)
	attempt_unlock(Unlocks.Watering)

def prep_soil():
	if get_ground_type() == Grounds.Grassland:
		till()

def water(threshold):
	if get_water() < threshold:
		if num_items(Items.Water) > 0:
			use_item(Items.Water)

def cure():
	if num_items(Items.Weird_Substance) > 0:
		use_item(Items.Weird_Substance)

def fertilize():
	if not can_harvest():
		if num_items(Items.Fertilizer) > 0:
			use_item(Items.Fertilizer)

def do_harvest():
	# Sunflowers need special harvest logic — only pick max petals for 8x bonus
	if get_entity_type() == Entities.Sunflower:
		if should_harvest_sunflower():
			harvest()
	elif can_harvest():
		harvest()
		
# ============================================================
#							movement
#
# 							
# ============================================================		

def move_drone(going_east, world):
	x = get_pos_x()
	if going_east:
		if x == world - 1:
			move(North)
			return False        # Flip to going west
		else:
			move(East)
			return True         # Still going east
	else:
		if x == 0:
			move(North)
			return True         # Flip to going east
		else:
			move(West)
			return False        # Still going west
			
# ============================================================
#							planting
#
# 							
# ============================================================		

def get_plant_for_stage(stage, x, y, quarter):
	if stage == 0:
		# Stage 0: Grass and trees, plus a sunflower strip on the east edge
		# We want power flowing as early as possible to speed up the drone
		if x == quarter - 1:                # Far right column of first quarter
			return Entities.Sunflower       # Dedicated sunflower column
		elif (x + y) % 2 == 0:
			return Entities.Tree
		else:
			return Entities.Grass

	elif stage == 1:
		# Stage 1: Heavy trees, keep sunflower strip going
		if x == quarter - 1:
			return Entities.Sunflower
		elif (x + y) % 3 == 0:
			return Entities.Grass
		else:
			return Entities.Tree

	elif stage == 2:
		# Stage 2: Carrots with tree border and sunflower strip
		in_tree_zone = (x < 2) or (y < 2)
		if in_tree_zone:
			return Entities.Tree
		elif x == quarter - 1:              # Keep sunflower column in carrot stage
			return Entities.Sunflower
		plant_type = (x + y) % 3
		return [Entities.Carrot, Entities.Grass, Entities.Carrot][plant_type]

	elif stage == 3:
		# Stage 3: Pumpkins + carrots + tree border + sunflower strip
		in_pumpkin_zone = (x < quarter and y < quarter) or (x >= quarter and y >= quarter)
		in_tree_zone = (x < 2) or (y < 2)
		if in_tree_zone:
			return Entities.Tree
		elif x == quarter - 1:              # Sunflower column runs full height
			return Entities.Sunflower
		elif in_pumpkin_zone:
			return Entities.Pumpkin
		else:
			return Entities.Carrot

	return Entities.Grass

def do_plant(stage, x, y, quarter):
	target_plant = get_plant_for_stage(stage, x, y, quarter)
	if get_entity_type() != target_plant:
		plant(target_plant)
