from wave_function_collapse import Tile


def create_dungeon_tiles() -> list[Tile]:
    FLOOR = 0
    WALL = 1
    CORNER_NW = 2
    CORNER_NE = 3
    CORNER_SW = 4
    CORNER_SE = 5
    DOOR_H = 6
    DOOR_V = 7
    START = 8
    END = 9
    TREASURE = 10
    TRAP = 11

    tiles = [
        Tile(
            tile_id=FLOOR,
            name="floor",
            color=(139, 119, 101),
            weight=10.0,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, START, END, TREASURE, TRAP},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, START, END, TREASURE, TRAP},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, START, END, TREASURE, TRAP},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, START, END, TREASURE, TRAP}
        ),
        Tile(
            tile_id=WALL,
            name="wall",
            color=(50, 50, 50),
            weight=8.0,
            up={WALL, CORNER_NW, CORNER_NE},
            down={WALL, CORNER_SW, CORNER_SE},
            left={WALL, CORNER_NW, CORNER_SW},
            right={WALL, CORNER_NE, CORNER_SE}
        ),
        Tile(
            tile_id=CORNER_NW,
            name="corner_nw",
            color=(60, 60, 60),
            weight=2.0,
            up={WALL, CORNER_NW, CORNER_NE},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, TREASURE, TRAP},
            left={WALL, CORNER_NW, CORNER_SW},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, TREASURE, TRAP}
        ),
        Tile(
            tile_id=CORNER_NE,
            name="corner_ne",
            color=(60, 60, 60),
            weight=2.0,
            up={WALL, CORNER_NW, CORNER_NE},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, TREASURE, TRAP},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, TREASURE, TRAP},
            right={WALL, CORNER_NE, CORNER_SE}
        ),
        Tile(
            tile_id=CORNER_SW,
            name="corner_sw",
            color=(60, 60, 60),
            weight=2.0,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, TREASURE, TRAP},
            down={WALL, CORNER_SW, CORNER_SE},
            left={WALL, CORNER_NW, CORNER_SW},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, TREASURE, TRAP}
        ),
        Tile(
            tile_id=CORNER_SE,
            name="corner_se",
            color=(60, 60, 60),
            weight=2.0,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, TREASURE, TRAP},
            down={WALL, CORNER_SW, CORNER_SE},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, TREASURE, TRAP},
            right={WALL, CORNER_NE, CORNER_SE}
        ),
        Tile(
            tile_id=DOOR_H,
            name="door_h",
            color=(139, 69, 19),
            weight=1.0,
            up={WALL, CORNER_SW, CORNER_SE},
            down={WALL, CORNER_NW, CORNER_NE},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, START, END, TREASURE, TRAP},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, START, END, TREASURE, TRAP}
        ),
        Tile(
            tile_id=DOOR_V,
            name="door_v",
            color=(139, 69, 19),
            weight=1.0,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, START, END, TREASURE, TRAP},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, START, END, TREASURE, TRAP},
            left={WALL, CORNER_NE, CORNER_SE},
            right={WALL, CORNER_NW, CORNER_SW}
        ),
        Tile(
            tile_id=START,
            name="start",
            color=(0, 255, 0),
            weight=0.1,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, END, TREASURE, TRAP},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, END, TREASURE, TRAP},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, END, TREASURE, TRAP},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, END, TREASURE, TRAP}
        ),
        Tile(
            tile_id=END,
            name="end",
            color=(255, 0, 0),
            weight=0.1,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, START, TREASURE, TRAP},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, START, TREASURE, TRAP},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, START, TREASURE, TRAP},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, START, TREASURE, TRAP}
        ),
        Tile(
            tile_id=TREASURE,
            name="treasure",
            color=(255, 215, 0),
            weight=0.3,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, START, END, TRAP},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, START, END, TRAP},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, START, END, TRAP},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, START, END, TRAP}
        ),
        Tile(
            tile_id=TRAP,
            name="trap",
            color=(139, 0, 139),
            weight=0.5,
            up={FLOOR, WALL, CORNER_SW, CORNER_SE, DOOR_V, START, END, TREASURE},
            down={FLOOR, WALL, CORNER_NW, CORNER_NE, DOOR_V, START, END, TREASURE},
            left={FLOOR, WALL, CORNER_NE, CORNER_SE, DOOR_H, START, END, TREASURE},
            right={FLOOR, WALL, CORNER_NW, CORNER_SW, DOOR_H, START, END, TREASURE}
        )
    ]
    
    return tiles


TILE_NAMES = {
    0: "floor",
    1: "wall",
    2: "corner_nw",
    3: "corner_ne",
    4: "corner_sw",
    5: "corner_se",
    6: "door_h",
    7: "door_v",
    8: "start",
    9: "end",
    10: "treasure",
    11: "trap"
}


def is_walkable(tile_id: int) -> bool:
    return tile_id in {0, 6, 7, 8, 9, 10, 11}