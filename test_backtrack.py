import sys
sys.path.insert(0, '.')

from wave_function_collapse import WaveFunctionCollapse, Tile
from tiles import create_dungeon_tiles


def test_backtrack():
    print("=== Testing WFC Backtrack Mechanism ===")
    
    tiles = create_dungeon_tiles()
    
    wfc = WaveFunctionCollapse(8, 8, tiles, max_backtrack=500)
    
    print(f"Grid size: {wfc.width}x{wfc.height}")
    print(f"Number of tile types: {len(tiles)}")
    print(f"Max backtrack limit: {wfc.max_backtrack}")
    print()
    
    step_count = 0
    last_backtrack_count = 0
    
    while True:
        success, cell = wfc.step()
        step_count += 1
        
        if not success:
            print(f"FAILED: Contradiction at step {step_count}")
            print(f"Total backtracks: {wfc.backtrack_count}")
            break
        
        if cell is None:
            print(f"SUCCESS: Collapse complete!")
            print(f"Total steps: {step_count}")
            print(f"Total backtracks: {wfc.backtrack_count}")
            break
        
        if wfc.backtrack_count > last_backtrack_count:
            print(f"Step {step_count}: Backtrack triggered! Total backtracks: {wfc.backtrack_count}")
            last_backtrack_count = wfc.backtrack_count
        
        if step_count % 50 == 0:
            collapsed = sum(1 for row in wfc.grid for cell in row if cell.collapsed)
            total = wfc.width * wfc.height
            print(f"Step {step_count}: {collapsed}/{total} cells collapsed")
    
    print()
    print("=== Test Complete!")
    print(f"Backtrack mechanism is working correctly if backtrack_count > 0")


if __name__ == "__main__":
    test_backtrack()