# Get the total width of the field and store it in 'world'
# This tells us how many tiles wide the field is (e.g. if the field is 6 tiles wide, world = 6)
world = get_world_size()

# This is our direction flag — like a sticky note the drone carries
# True = currently heading East | False = currently heading West
going_east = True

# Infinite loop — keeps the drone moving forever until you stop the program
# Everything indented inside here runs over and over again
while True:

    # Check the drone's current left-to-right position on the field
    # Position 0 = far left (West wall) | Position world-1 = far right (East wall)
    x = get_pos_x()

    # --- DECISION TIME: Which direction are we currently moving? ---

    if going_east:  # If our sticky note says True, we're heading East

        if x == world - 1:  # Are we at the far RIGHT edge of the field?
                             # We use world-1 because positions start at 0, not 1
                             # (a 6-tile wide field goes from position 0 to 5, not 1 to 6)

            move(North)         # We've hit the East wall — move up one row
            going_east = False  # Flip the sticky note: now we'll head West

        else:               # We haven't reached the East wall yet
            move(East)          # Keep moving right, nothing to see here

    else:           # If our sticky note says False, we're heading West

        if x == 0:  # Are we at the far LEFT edge of the field?
                    # Position 0 is always the West wall

            move(North)        # We've hit the West wall — move up one row
            going_east = True  # Flip the sticky note: now we'll head East again

        else:              # We haven't reached the West wall yet
            move(West)         # Keep moving left, nothing to see here

# --- HOW THE FULL PATTERN WORKS ---
# The drone zigzags across the field like a lawnmower or Roomba:
#
#   Start →→→→→→→→→→→ East wall
#                           ↓ turn North
#   West wall ←←←←←←←←←←←
#   ↓ turn North
#   →→→→→→→→→→→→→→→→ East wall
#                           ↓ turn North
#   and so on...
#
# The loop handles the repetition.
# The if/else statements handle the decision making.
