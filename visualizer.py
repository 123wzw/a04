import pygame
from wave_function_collapse import WaveFunctionCollapse, Tile
from typing import List, Tuple, Any


class DungeonVisualizer:
    def __init__(self, wfc: WaveFunctionCollapse, tile_size: int = 32):
        self.wfc = wfc
        self.tile_size = tile_size
        self.width = wfc.width * tile_size
        self.height = wfc.height * tile_size
        
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("WFC Dungeon Generator")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.symbol_font = pygame.font.Font(None, 28)
        
        self.running = True
        self.paused = False
        self.speed = 10
        self.step_count = 0
        self.monsters: List[Any] = []
        self.items: List[Any] = []

    def set_entities(self, monsters: List[Any], items: List[Any]):
        self.monsters = monsters
        self.items = items

    def draw_cell(self, x: int, y: int, cell):
        rect = pygame.Rect(
            x * self.tile_size,
            y * self.tile_size,
            self.tile_size,
            self.tile_size
        )
        
        if cell.collapsed:
            tile = self.wfc.tile_dict[cell.tile_id]
            pygame.draw.rect(self.screen, tile.color, rect)
            pygame.draw.rect(self.screen, (30, 30, 30), rect, 1)
        else:
            entropy = cell.entropy()
            max_entropy = len(self.wfc.tiles)
            intensity = int(200 * (1 - entropy / max_entropy))
            color = (100 + intensity, 100, 150)
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, (50, 50, 50), rect, 1)
            
            text = self.font.render(str(entropy), True, (255, 255, 255))
            text_rect = text.get_rect(center=rect.center)
            self.screen.blit(text, text_rect)

    def draw_entities(self):
        for item in self.items:
            center_x = item.x * self.tile_size + self.tile_size // 2
            center_y = item.y * self.tile_size + self.tile_size // 2
            text = self.symbol_font.render(item.symbol, True, item.color)
            text_rect = text.get_rect(center=(center_x, center_y))
            self.screen.blit(text, text_rect)
        
        for monster in self.monsters:
            center_x = monster.x * self.tile_size + self.tile_size // 2
            center_y = monster.y * self.tile_size + self.tile_size // 2
            text = self.symbol_font.render(monster.symbol, True, monster.color)
            text_rect = text.get_rect(center=(center_x, center_y))
            self.screen.blit(text, text_rect)

    def draw(self):
        self.screen.fill((20, 20, 20))
        
        for y, row in enumerate(self.wfc.grid):
            for x, cell in enumerate(row):
                self.draw_cell(x, y, cell)
        
        if all(cell.collapsed for row in self.wfc.grid for cell in row):
            self.draw_entities()
        
        info_text = f"Steps: {self.step_count} | Backtracks: {self.wfc.backtrack_count} | Speed: {self.speed}"
        text = self.font.render(info_text, True, (255, 255, 255))
        self.screen.blit(text, (10, 10))
        
        if self.monsters or self.items:
            entity_text = f"Monsters: {len(self.monsters)} | Items: {len(self.items)}"
            entity_surface = self.font.render(entity_text, True, (200, 200, 200))
            self.screen.blit(entity_surface, (10, 70))
            help_y = 100
        else:
            help_y = 40
        
        help_text = f"SPACE: Pause | R: Reset | UP/DOWN: Speed"
        help_surface = self.font.render(help_text, True, (200, 200, 200))
        self.screen.blit(help_surface, (10, help_y))
        
        pygame.display.flip()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                elif event.key == pygame.K_r:
                    self.wfc.reset()
                    self.step_count = 0
                    self.monsters = []
                    self.items = []
                elif event.key == pygame.K_UP:
                    self.speed = min(100, self.speed + 5)
                elif event.key == pygame.K_DOWN:
                    self.speed = max(1, self.speed - 5)

    def run_visualization(self, steps_per_frame: int = 1) -> bool:
        while self.running:
            self.handle_events()
            
            if not self.paused:
                for _ in range(steps_per_frame):
                    success, cell = self.wfc.step()
                    if not success:
                        print(f"Max backtracks reached ({self.wfc.max_backtrack})! Resetting...")
                        self.wfc.reset()
                        self.step_count = 0
                        break
                    if cell is not None:
                        self.step_count += 1
            
            self.draw()
            self.clock.tick(self.speed)
            
            if all(cell.collapsed for row in self.wfc.grid for cell in row):
                self.paused = True
                print(f"Collapse complete! Total backtracks: {self.wfc.backtrack_count}")
                break
        
        return self.running

    def wait_close(self):
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        waiting = False
                        return True
            self.draw()
            self.clock.tick(30)
        
        pygame.quit()
        return False