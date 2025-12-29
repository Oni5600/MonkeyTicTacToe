import pygame as pg
import sys
from random import randint

WIN_SIZE = 700
CELL_SIZE = WIN_SIZE // 3
INF = float('inf')
vec2 = pg.math.Vector2
CELL_CENTER = vec2(CELL_SIZE / 2)


class MonkeyTicTacToe:
    def __init__(self, game):
        self.game = game
        self.bgimage = self.get_scaled_image(path='resources/bg.jpg', res=(WIN_SIZE, WIN_SIZE))
        self.Oimage = self.get_scaled_image(path='resources/o.png', res=(CELL_SIZE, CELL_SIZE))
        self.Ximage = self.get_scaled_image(path='resources/x.png', res=(CELL_SIZE, CELL_SIZE))

        self.game_array = [[INF, INF, INF],
                           [INF, INF, INF],
                           [INF, INF, INF]]
        self.player = 1  #make x go first

        self.line_indicates_array = [[(0, 0), (0, 1), (0, 2)],
                                     [(1, 0), (1, 1), (1, 2)],
                                     [(2, 0), (2, 1), (2, 2)],
                                     [(0, 0), (1, 0), (2, 0)],
                                     [(0, 1), (1, 1), (2, 1)],
                                     [(0, 2), (1, 2), (2, 2)],
                                     [(0, 0), (1, 1), (2, 2)],
                                     [(0, 2), (1, 1), (2, 0)]]
        self.winner = None
        self.font = pg.font.SysFont('Tahoma', CELL_SIZE // 5, True)
        self.game_steps = 0

    def check_winner(self):
        for line_indices in self.line_indicates_array:
            sum_line = sum(self.game_array[i][j] for i, j in line_indices)
            if sum_line in {0, 3}:
                self.winner = "XO"[sum_line == 0]
                self.winner_line = [vec2(line_indices[0][::-1]) * CELL_SIZE + CELL_CENTER,
                                    vec2(line_indices[2][::-1]) * CELL_SIZE + CELL_CENTER]

    def run_game_process(self):
        # input, updates
        current_cell = vec2(pg.mouse.get_pos()) // CELL_SIZE
        col, row = map(int, current_cell)
        left_click = pg.mouse.get_pressed()[0]

        #Check if the row and column are in valid grid bounds so it doesn't crash (0-2)
        if 0 <= row < 3 and 0 <= col < 3:  #row and column are in bounds
            #Makes click only work if not filled in
            if left_click and self.game_array[row][col] == INF and not self.winner:
                self.game_array[row][col] = self.player
                self.player = 1 - self.player  #players take turns
                self.game_steps += 1
                self.check_winner()

    def draw_objects(self):
        #Puts x and o on grid
        for y, row in enumerate(self.game_array):
            for x, obj in enumerate(row):
                if obj == 0:  #player1
                    self.game.screen.blit(self.Oimage, (x * CELL_SIZE, y * CELL_SIZE))
                elif obj == 1:  #player2
                    self.game.screen.blit(self.Ximage, (x * CELL_SIZE, y * CELL_SIZE))

    def draw_winner(self):
        if self.winner:
            #changes vec2 objects to tuples (x, y) before passing to pg.draw.line
            start_pos = (self.winner_line[0].x, self.winner_line[0].y)
            end_pos = (self.winner_line[1].x, self.winner_line[1].y)
            pg.draw.line(self.game.screen, 'blue', start_pos, end_pos, CELL_SIZE // 10)
            label = self.font.render(f' "{self.winner}" wins!', True, 'white', 'black')
            self.game.screen.blit(label, (WIN_SIZE // 2 - label.get_width() // 2, WIN_SIZE // 4))

    def draw_draw(self):
        if self.game_steps == 9 and not self.winner:
            label = self.font.render("Draw!", True, 'white', 'black')
            self.game.screen.blit(label, (WIN_SIZE // 2 - label.get_width() // 2, WIN_SIZE // 4))

    def draw(self):
        #Draw objects from images
        self.game.screen.blit(self.bgimage, (0, 0))
        self.draw_objects()
        self.draw_winner()
        self.draw_draw()  #"Draw!"

    @staticmethod
    def get_scaled_image(path, res):
        img = pg.image.load(path)
        return pg.transform.smoothscale(img, res)

    def print_caption(self):
        #changes caption on turn
        pg.display.set_caption(f'{"X\'s" if self.player == 1 else "O\'s"} turn!')
        if self.winner:
            pg.display.set_caption(f' "{self.winner}" wins! Press SPACE to Play Again!')
        elif self.game_steps == 9 and not self.winner:
            pg.display.set_caption(f'Draw! Press Space to Restart!')

    def run(self):
        #run game
        self.print_caption()
        self.draw()
        self.run_game_process()


class Game:
    def __init__(self):
        #initialize game
        pg.init()
        self.screen = pg.display.set_mode((WIN_SIZE, WIN_SIZE))
        self.clock = pg.time.Clock()
        self.tic_tac_toe = MonkeyTicTacToe(self)

    def new_game(self):
        self.tic_tac_toe = MonkeyTicTacToe(self)

    def check_events(self):
        #Handle events, interactions
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    self.new_game()
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    sys.exit()


    def run(self):
        while True:
            self.check_events()  #Check for input
            self.tic_tac_toe.run()  #Run game (draw background, process clicks)
            pg.display.update()  #Update display
            self.clock.tick(60)  #framerate


#startgame
if __name__ == '__main__':
    game = Game()
    game.run()
