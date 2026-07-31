import pygame
import random
from collections import namedtuple


BLUE = (0, 0, 255)
GRID_WIDTH = 60
GRID_HEIGHT = 35
BOX_SIZE = 20
WINDOW_HEIGHT = BOX_SIZE*GRID_HEIGHT
WINDOW_WIDTH = BOX_SIZE*GRID_WIDTH

Point = namedtuple('Point', 'x,y')


class Snake_Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()

        self.snake = self.Snake(self.screen, self)
        self.food = self.create_food()

        self.running = True
        self.DIR = [(0, -1), (1, 0), (0, 1), (-1, 0)]

    class Snake:
        def __init__(self, screen, game):
            self.body = [Point(5, 5), Point(5, 4), Point(5, 3)]
            self.screen = screen
            self.game = game
            self.dir = (0, 1)
            self.can_extend = False

        def update(self):
            self.draw()
            self.move()
            self.check_eve()

        def check_eve(self):
            if self.body[0] == self.game.food:
                self.game.food = self.game.create_food()
                self.can_extend = True

            if self.body[0][0] >= GRID_WIDTH or self.body[0][0] < 0 or self.body[0][1] >= GRID_HEIGHT or self.body[0][1] < 0 or self.body[0] in self.body[1:]:
                self.game.reset()
                # running = False

        def move(self):
            new_head = Point(self.body[0].x + self.dir[0],
                             self.body[0].y + self.dir[1])
            self.body.insert(0, new_head)
            if not self.can_extend:
                self.body.pop()
            self.can_extend = False

        def draw(self):
            for part in self.body:
                pygame.draw.rect(
                    self.screen, BLUE, (part[0]*BOX_SIZE, part[1]*BOX_SIZE, BOX_SIZE, BOX_SIZE))

    def create_food(self):
        while True:
            food_x = random.randint(0, GRID_WIDTH-1)
            food_y = random.randint(0, GRID_HEIGHT-1)
            food = Point(food_x, food_y)
            if food not in self.snake.body:
                break
        return food

    def allow_change_dir(self, new_dir):
        if self.snake.dir == (-new_dir[0], -new_dir[1]):
            return False
        return True

    def reset(self):
        self.clock = pygame.time.Clock()
        self.snake = self.Snake(self.screen, self)
        self.food = self.create_food()

    def is_point_invalid(self, point):
        out_bound = point.x < 0 or point.y < 0 or point.x >= GRID_WIDTH or point.y >= GRID_HEIGHT
        eat_itself = point in self.snake.body[1:]
        return (out_bound or eat_itself)

    def run(self):
        while self.running:
            self.screen.fill((0, 0, 0))
            self.snake.update()
            pygame.draw.rect(self.screen, (255, 0, 0),
                             (self.food[0]*BOX_SIZE, self.food[1]*BOX_SIZE, BOX_SIZE, BOX_SIZE))
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    match event.key:
                        case pygame.K_ESCAPE:
                            self.running = False
                        case pygame.K_h:
                            if self.allow_change_dir((-1, 0)):
                                self.snake.dir = (-1, 0)
                        case pygame.K_j:
                            if self.allow_change_dir((0, 1)):
                                self.snake.dir = (0, 1)
                        case pygame.K_l:
                            if self.allow_change_dir((1, 0)):
                                self.snake.dir = (1, 0)
                        case pygame.K_k:
                            if self.allow_change_dir((0, -1)):
                                self.snake.dir = (0, -1)
            self.clock.tick(15)


if __name__ == "__main__":
    play = Snake_Game()
    play.run()
