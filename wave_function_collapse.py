import random
import copy
from typing import List, Set, Dict, Tuple, Optional


class Tile:
    def __init__(self, tile_id: int, name: str, color: Tuple[int, int, int],
                 up: Set[int] = None, down: Set[int] = None,
                 left: Set[int] = None, right: Set[int] = None,
                 weight: float = 1.0):
        self.id = tile_id
        self.name = name
        self.color = color
        self.up = up or set()
        self.down = down or set()
        self.left = left or set()
        self.right = right or set()
        self.weight = weight


class Cell:
    def __init__(self, x: int, y: int, tile_count: int):
        self.x = x
        self.y = y
        self.possible_tiles: Set[int] = set(range(tile_count))
        self.collapsed: bool = False
        self.tile_id: Optional[int] = None

    def entropy(self) -> int:
        return len(self.possible_tiles)

    def collapse(self, tile_id: Optional[int] = None, tile_dict=None):
        if tile_id is not None:
            self.tile_id = tile_id
        else:
            if tile_dict is not None:
                possible_list = list(self.possible_tiles)
                weights = [tile_dict[t].weight for t in possible_list]
                total_weight = sum(weights)
                if total_weight > 0:
                    r = random.uniform(0, total_weight)
                    cumulative = 0
                    for i, w in enumerate(weights):
                        cumulative += w
                        if r <= cumulative:
                            self.tile_id = possible_list[i]
                            break
                    else:
                        self.tile_id = random.choice(possible_list)
                else:
                    self.tile_id = random.choice(possible_list)
            else:
                self.tile_id = random.choice(list(self.possible_tiles))
        self.possible_tiles = {self.tile_id}
        self.collapsed = True

    def copy(self) -> 'Cell':
        new_cell = Cell(self.x, self.y, 0)
        new_cell.possible_tiles = set(self.possible_tiles)
        new_cell.collapsed = self.collapsed
        new_cell.tile_id = self.tile_id
        return new_cell


class Memento:
    def __init__(self, grid: List[List[Cell]], cell_x: int, cell_y: int,
                 chosen_tile: int, remaining_tiles: Set[int]):
        self.grid = [[cell.copy() for cell in row] for row in grid]
        self.cell_x = cell_x
        self.cell_y = cell_y
        self.chosen_tile = chosen_tile
        self.remaining_tiles = remaining_tiles


class WaveFunctionCollapse:
    def __init__(self, width: int, height: int, tiles: List[Tile], max_backtrack: int = 1000):
        self.width = width
        self.height = height
        self.tiles = tiles
        self.tile_dict = {tile.id: tile for tile in tiles}
        self.grid: List[List[Cell]] = []
        self.backtrack_stack: List[Memento] = []
        self.max_backtrack = max_backtrack
        self.backtrack_count = 0
        self.initialize_grid()

    def initialize_grid(self):
        self.grid = [
            [Cell(x, y, len(self.tiles)) for x in range(self.width)]
            for y in range(self.height)
        ]
        self.backtrack_stack = []
        self.backtrack_count = 0

    def get_min_entropy_cell(self) -> Optional[Cell]:
        min_entropy = float('inf')
        min_cells: List[Cell] = []
        
        for row in self.grid:
            for cell in row:
                if not cell.collapsed:
                    entropy = cell.entropy()
                    if entropy < min_entropy:
                        min_entropy = entropy
                        min_cells = [cell]
                    elif entropy == min_entropy:
                        min_cells.append(cell)
        
        if not min_cells:
            return None
        
        return random.choice(min_cells)

    def get_neighbors(self, cell: Cell) -> Dict[str, Optional[Cell]]:
        x, y = cell.x, cell.y
        neighbors = {
            'up': self.grid[y-1][x] if y > 0 else None,
            'down': self.grid[y+1][x] if y < self.height - 1 else None,
            'left': self.grid[y][x-1] if x > 0 else None,
            'right': self.grid[y][x+1] if x < self.width - 1 else None
        }
        return neighbors

    def propagate(self, start_cell: Cell) -> bool:
        stack: List[Cell] = [start_cell]
        
        while stack:
            cell = stack.pop()
            neighbors = self.get_neighbors(cell)
            
            for direction, neighbor in neighbors.items():
                if neighbor is None or neighbor.collapsed:
                    continue
                
                opposite_dir = {
                    'up': 'down',
                    'down': 'up',
                    'left': 'right',
                    'right': 'left'
                }[direction]
                
                allowed_tiles: Set[int] = set()
                for tile_id in cell.possible_tiles:
                    tile = self.tile_dict[tile_id]
                    allowed_tiles.update(getattr(tile, direction))
                
                new_possible = neighbor.possible_tiles & allowed_tiles
                
                if len(new_possible) == 0:
                    return False
                
                if new_possible != neighbor.possible_tiles:
                    neighbor.possible_tiles = new_possible
                    stack.append(neighbor)
        
        return True

    def restore_from_memento(self, memento: Memento):
        self.grid = memento.grid
        self.backtrack_count += 1

    def step(self) -> Tuple[bool, Optional[Cell]]:
        cell = self.get_min_entropy_cell()
        
        if cell is None:
            return True, None
        
        possible_tiles = list(cell.possible_tiles)
        
        if len(possible_tiles) > 1:
            remaining_tiles = set(possible_tiles[1:])
            memento = Memento(
                self.grid,
                cell.x, cell.y,
                possible_tiles[0],
                remaining_tiles
            )
            self.backtrack_stack.append(memento)
        
        cell.collapse(tile_id=possible_tiles[0], tile_dict=self.tile_dict)
        
        success = self.propagate(cell)
        
        if not success:
            while self.backtrack_stack and self.backtrack_count < self.max_backtrack:
                memento = self.backtrack_stack.pop()
                
                if memento.remaining_tiles:
                    self.restore_from_memento(memento)
                    
                    retry_cell = self.grid[memento.cell_y][memento.cell_x]
                    next_tile = memento.remaining_tiles.pop()
                    
                    if memento.remaining_tiles:
                        new_memento = Memento(
                            self.grid,
                            memento.cell_x, memento.cell_y,
                            next_tile,
                            memento.remaining_tiles
                        )
                        self.backtrack_stack.append(new_memento)
                    
                    retry_cell.collapse(tile_id=next_tile, tile_dict=self.tile_dict)
                    
                    if self.propagate(retry_cell):
                        return True, retry_cell
                
                self.backtrack_count += 1
            
            return False, None
        
        return True, cell

    def run(self) -> bool:
        while True:
            success, _ = self.step()
            if not success:
                return False
            if all(cell.collapsed for row in self.grid for cell in row):
                return True

    def get_grid(self) -> List[List[Optional[int]]]:
        return [
            [cell.tile_id for cell in row]
            for row in self.grid
        ]

    def reset(self):
        self.initialize_grid()