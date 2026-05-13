from wave_function_collapse import WaveFunctionCollapse
from tiles import create_dungeon_tiles, is_walkable
from visualizer import DungeonVisualizer
from entities import DungeonPopulator
from collections import deque


def check_connectivity(grid, start_tile: int = 8, end_tile: int = 9) -> bool:
    height = len(grid)
    width = len(grid[0])
    
    start_pos = None
    end_pos = None
    
    for y in range(height):
        for x in range(width):
            if grid[y][x] == start_tile:
                start_pos = (x, y)
            elif grid[y][x] == end_tile:
                end_pos = (x, y)
    
    if start_pos is None or end_pos is None:
        return False
    
    visited = set()
    queue = deque([start_pos])
    visited.add(start_pos)
    
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while queue:
        x, y = queue.popleft()
        
        if (x, y) == end_pos:
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < width and 0 <= ny < height:
                if (nx, ny) not in visited:
                    tile_id = grid[ny][nx]
                    if tile_id is not None and is_walkable(tile_id):
                        visited.add((nx, ny))
                        queue.append((nx, ny))
    
    return False


def generate_connected_dungeon(wfc: WaveFunctionCollapse, visualizer: DungeonVisualizer,
                                max_attempts: int = 100) -> bool:
    for attempt in range(max_attempts):
        print(f"Attempt {attempt + 1}/{max_attempts}...")
        
        wfc.reset()
        visualizer.step_count = 0
        visualizer.paused = False
        
        running = visualizer.run_visualization(steps_per_frame=5)
        
        if not running:
            return False
        
        grid = wfc.get_grid()
        
        if check_connectivity(grid):
            print("Dungeon is connected!")
            return True
        else:
            print("Dungeon not connected, retrying...")
    
    print(f"Failed to generate connected dungeon after {max_attempts} attempts")
    return False


def place_start_and_end(wfc: WaveFunctionCollapse) -> bool:
    width = wfc.width
    height = wfc.height
    
    start_x = 1
    start_y = 1
    
    end_x = width - 2
    end_y = height - 2
    
    if start_y < height and start_x < width:
        wfc.grid[start_y][start_x].collapse(tile_id=8)
        if not wfc.propagate(wfc.grid[start_y][start_x]):
            return False
    
    if end_y < height and end_x < width:
        wfc.grid[end_y][end_x].collapse(tile_id=9)
        if not wfc.propagate(wfc.grid[end_y][end_x]):
            return False
    
    return True


def main():
    MAP_WIDTH = 20
    MAP_HEIGHT = 15
    TILE_SIZE = 32
    
    tiles = create_dungeon_tiles()
    
    while True:
        wfc = WaveFunctionCollapse(MAP_WIDTH, MAP_HEIGHT, tiles, max_backtrack=2000)
        
        if not place_start_and_end(wfc):
            print("Failed to place start and end, retrying...")
            continue
        
        visualizer = DungeonVisualizer(wfc, TILE_SIZE)
        
        success = generate_connected_dungeon(wfc, visualizer)
        
        if success:
            grid = wfc.get_grid()
            
            treasure_count = sum(row.count(10) for row in grid)
            trap_count = sum(row.count(11) for row in grid)
            print(f"生成了 {treasure_count} 个宝箱房和 {trap_count} 个陷阱")
            
            populator = DungeonPopulator(grid)
            monsters, items = populator.populate_all(
                monster_count=int(MAP_WIDTH * MAP_HEIGHT * 0.03),
                item_count=int(MAP_WIDTH * MAP_HEIGHT * 0.05)
            )
            
            visualizer.set_entities(monsters, items)
            
            print("\nControls:")
            print("- SPACE: Pause/Resume")
            print("- R: Generate new dungeon")
            print("- UP/DOWN: Adjust speed")
            print("- Close window: Exit")
            
            restart = visualizer.wait_close()
            if not restart:
                break
        else:
            visualizer.wait_close()
            break


if __name__ == "__main__":
    main()