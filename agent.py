from snake_game import Snake_Game


class Agent:
    def __init__(self):
        pass

    def get_state(self, game):
        snake = game.snake
        head = snake.body[0]
        is_dir_u = snake.dir == game.DIR[0]
        is_dir_d = snake.dir == game.DIR[2]
        is_dir_l = snake.dir == game.DIR[1]
        is_dir_r = snake.dir == game.DIR[3]
        point_u = (head.x+game.DIR[0], head.y+game.DIR[0])
        point_d = (head.x+game.DIR[2], head.y+game.DIR[2])
        point_l = (head.x+game.DIR[1], head.y+game.DIR[1])
        point_r = (head.x+game.DIR[3], head.y+game.DIR[3])
        state = []
        return state


def train():
    agent = Agent()
    game = Snake_Game()
    while True:
        state_old = agent.get_state(game)
