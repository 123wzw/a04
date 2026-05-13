import random
from typing import List, Tuple, Dict, Any
from tiles import is_walkable


class Entity:
    def __init__(self, x: int, y: int, name: str, color: Tuple[int, int, int], symbol: str):
        self.x = x
        self.y = y
        self.name = name
        self.color = color
        self.symbol = symbol


class Monster(Entity):
    def __init__(self, x: int, y: int, monster_type: str):
        monster_types = {
            "slime": ("史莱姆", (0, 255, 127), "S"),
            "goblin": ("哥布林", (255, 140, 0), "G"),
            "skeleton": ("骷髅", (200, 200, 200), "K"),
            "bat": ("蝙蝠", (128, 0, 128), "B"),
            "orc": ("兽人", (139, 69, 19), "O")
        }
        name, color, symbol = monster_types.get(monster_type, ("未知", (255, 255, 255), "?"))
        super().__init__(x, y, name, color, symbol)
        self.monster_type = monster_type


class Item(Entity):
    def __init__(self, x: int, y: int, item_type: str):
        item_types = {
            "health_potion": ("生命药水", (255, 0, 0), "♥"),
            "key": ("钥匙", (255, 255, 0), "⚷"),
            "gold": ("金币", (255, 215, 0), "○"),
            "sword": ("剑", (192, 192, 192), "†"),
            "shield": ("盾", (0, 100, 255), "◇")
        }
        name, color, symbol = item_types.get(item_type, ("未知", (255, 255, 255), "?"))
        super().__init__(x, y, name, color, symbol)
        self.item_type = item_type


class DungeonPopulator:
    def __init__(self, grid: List[List[int]]):
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0]) if grid else 0
        self.monsters: List[Monster] = []
        self.items: List[Item] = []
        self.walkable_positions: List[Tuple[int, int]] = []
        self._find_walkable_positions()

    def _find_walkable_positions(self):
        for y in range(self.height):
            for x in range(self.width):
                if is_walkable(self.grid[y][x]):
                    tile_id = self.grid[y][x]
                    if tile_id not in {8, 9}:
                        self.walkable_positions.append((x, y))
        random.shuffle(self.walkable_positions)

    def _get_distance_from_start(self, x: int, y: int) -> float:
        start_x, start_y = 1, 1
        for cy in range(self.height):
            for cx in range(self.width):
                if self.grid[cy][cx] == 8:
                    start_x, start_y = cx, cy
                    break
        return ((x - start_x) ** 2 + (y - start_y) ** 2) ** 0.5

    def populate_monsters(self, count: int = 5) -> List[Monster]:
        monster_types = ["slime", "goblin", "skeleton", "bat", "orc"]
        weights = [0.3, 0.25, 0.2, 0.15, 0.1]
        
        available_positions = list(self.walkable_positions)
        positions_used = set()
        
        for _ in range(min(count, len(available_positions))):
            if not available_positions:
                break
            
            pos_idx = random.randint(0, len(available_positions) - 1)
            x, y = available_positions.pop(pos_idx)
            
            while (x, y) in positions_used and available_positions:
                pos_idx = random.randint(0, len(available_positions) - 1)
                x, y = available_positions.pop(pos_idx)
            
            if (x, y) in positions_used:
                continue
            
            dist = self._get_distance_from_start(x, y)
            if dist > 8:
                monster_type = random.choices(monster_types, weights=weights)[0]
            elif dist > 4:
                monster_type = random.choice(["slime", "goblin", "bat"])
            else:
                monster_type = random.choice(["slime", "bat"])
            
            monster = Monster(x, y, monster_type)
            self.monsters.append(monster)
            positions_used.add((x, y))
        
        return self.monsters

    def populate_items(self, count: int = 8) -> List[Item]:
        item_types = ["health_potion", "key", "gold", "sword", "shield"]
        weights = [0.3, 0.15, 0.35, 0.1, 0.1]
        
        available_positions = list(self.walkable_positions)
        positions_used = {(m.x, m.y) for m in self.monsters}
        
        for _ in range(min(count, len(available_positions))):
            if not available_positions:
                break
            
            pos_idx = random.randint(0, len(available_positions) - 1)
            x, y = available_positions.pop(pos_idx)
            
            while (x, y) in positions_used and available_positions:
                pos_idx = random.randint(0, len(available_positions) - 1)
                x, y = available_positions.pop(pos_idx)
            
            if (x, y) in positions_used:
                continue
            
            item_type = random.choices(item_types, weights=weights)[0]
            item = Item(x, y, item_type)
            self.items.append(item)
            positions_used.add((x, y))
        
        return self.items

    def populate_treasure_room_items(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] == 10:
                    if random.random() < 0.7:
                        item_type = random.choice(["gold", "sword", "shield", "key"])
                        item = Item(x, y, item_type)
                        self.items.append(item)

    def populate_all(self, monster_count: int = 5, item_count: int = 8):
        self.populate_monsters(monster_count)
        self.populate_treasure_room_items()
        self.populate_items(item_count)
        
        print(f"生成了 {len(self.monsters)} 只怪物")
        print(f"生成了 {len(self.items)} 个道具")
        
        return self.monsters, self.items


def get_entity_at(monsters: List[Monster], items: List[Item], 
                  x: int, y: int) -> Tuple[Any, str]:
    for monster in monsters:
        if monster.x == x and monster.y == y:
            return monster, "monster"
    for item in items:
        if item.x == x and item.y == y:
            return item, "item"
    return None, ""