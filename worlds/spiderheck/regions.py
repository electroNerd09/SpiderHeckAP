from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import SpiderHeckWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: SpiderHeckWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: SpiderHeckWorld) -> None:
    # Creating a region is as simple as calling the constructor of the Region class.
    lobby = Region("Lobby", world.player, world.multiworld)
    tiers_of_heck_1 = Region("Tiers of Heck 1", world.player, world.multiworld)
    tiers_of_heck_2 = Region("Tiers of Heck 2", world.player, world.multiworld)
    tiers_of_heck_3 = Region("Tiers of Heck 3", world.player, world.multiworld)
    tiers_of_heck_4 = Region("Tiers of Heck 4", world.player, world.multiworld)
    tiers_of_heck_5 = Region("Tiers of Heck 5", world.player, world.multiworld)
    tiers_of_heck_6 = Region("Tiers of Heck 6", world.player, world.multiworld)
    tiers_of_heck_7 = Region("Tiers of Heck 7", world.player, world.multiworld)
    tiers_of_heck_8 = Region("Tiers of Heck 8", world.player, world.multiworld)
    tiers_of_heck_9 = Region("Tiers of Heck 9", world.player, world.multiworld)

    # Let's put all these regions in a list.
    regions = [lobby, tiers_of_heck_1, tiers_of_heck_2, tiers_of_heck_3, tiers_of_heck_4, tiers_of_heck_5, tiers_of_heck_6, tiers_of_heck_7, tiers_of_heck_8, tiers_of_heck_9]

    # Some regions may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    #if world.options.hammer:
    #    top_middle_room = Region("Top Middle Room", world.player, world.multiworld)
    #    regions.append(top_middle_room)

    # We now need to add these regions to multiworld.regions so that AP knows about their existence.
    world.multiworld.regions += regions


def connect_regions(world: SpiderHeckWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    lobby = world.get_region("Lobby")
    tiers_of_heck_1 = world.get_region("Tiers of Heck 1")
    tiers_of_heck_2 = world.get_region("Tiers of Heck 2")
    tiers_of_heck_3 = world.get_region("Tiers of Heck 3")
    tiers_of_heck_4 = world.get_region("Tiers of Heck 4")
    tiers_of_heck_5 = world.get_region("Tiers of Heck 5")
    tiers_of_heck_6 = world.get_region("Tiers of Heck 6")
    tiers_of_heck_7 = world.get_region("Tiers of Heck 7")
    tiers_of_heck_8 = world.get_region("Tiers of Heck 8")
    tiers_of_heck_9 = world.get_region("Tiers of Heck 9")

    # Okay, now we can get connecting. For this, we need to create Entrances.
    # Entrances are inherently one-way, but crucially, AP assumes you can always return to the origin region.
    # One way to create an Entrance is by calling the Entrance constructor.
    #overworld_to_bottom_right_room = Entrance(world.player, "Overworld to Bottom Right Room", parent=overworld)
    #overworld.exits.append(overworld_to_bottom_right_room)

    # You can then connect the Entrance to the target region.
    #overworld_to_bottom_right_room.connect(bottom_right_room)

    # An even easier way is to use the region.connect helper.
    #overworld.connect(right_room, "Overworld to Right Room")
    #right_room.connect(final_boss_room, "Right Room to Final Boss Room")
    lobby.connect(tiers_of_heck_1, "Lobby to Tiers of Heck 1")
    lobby.connect(tiers_of_heck_2, "Lobby to Tiers of Heck 2")
    lobby.connect(tiers_of_heck_3, "Lobby to Tiers of Heck 3")
    lobby.connect(tiers_of_heck_4, "Lobby to Tiers of Heck 4")
    lobby.connect(tiers_of_heck_5, "Lobby to Tiers of Heck 5")
    lobby.connect(tiers_of_heck_6, "Lobby to Tiers of Heck 6")
    lobby.connect(tiers_of_heck_7, "Lobby to Tiers of Heck 7")
    lobby.connect(tiers_of_heck_8, "Lobby to Tiers of Heck 8")
    lobby.connect(tiers_of_heck_9, "Lobby to Tiers of Heck 9")

    # The region.connect helper even allows adding a rule immediately.
    # We'll talk more about rule creation in the set_all_rules() function in rules.py.
    #overworld.connect(top_left_room, "Overworld to Top Left Room", lambda state: state.has("Key", world.player))

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.
    #if world.options.hammer:
    #    top_middle_room = world.get_region("Top Middle Room")
    #    overworld.connect(top_middle_room, "Overworld to Top Middle Room")
