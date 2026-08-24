# ## 5. Jeu du morpion (Tic-Tac-Toe, OXO)

# ### description
# Dans une grille de 3 sur 3, deux joueurs s'affrontent pour être le premier joueur à effectuer
# une ligne de 3 caractères identiques (O pour un joueur, X pour l'autre). La ligne finale peut
# être horizontale, verticale ou oblique.

# Le jeu se déroule en tour par tour.
# - Afficher une grille vide.
# - Faîtes le placement d’un symbole dans une case souhaitée en cliquant sur la case.
# - Implémenter la fonction du tour par tour et de restreindre les cases déjà occupées.
# - Vérifier les conditions de fin de jeu.

# ### tips: 
# - la grille peut se faire avec une liste de liste
# - implémenter le joueur adverse avec le module random

# Ensuite, Implémentez un joueur IA plus avancé que l'aléatoire /"random" pour le "jeu du morpion". 
# implémenter différents niveaux: 
# 1. l'algo/IA doit vérifier lors de son tour si elle a un coup gagnant, et jouer ce coup
# 2. en plus, l'algo/IA doit vérifier lors de son tour si son adversaire (donc vous) a un coup gagnant après elle. L'IA ne doit pas jouer de coups qui vous font gagner (si possible).

import pygame as pg
import random

TITLE = "OXO"
GRID_SIZE = 3
TILE_SIZE = 80
WHITE = [255,255,255]
BLACK = [0,0,0]
RED = [255,0,0]
BLUE = [0,0,255]
FPS = 1

class Grid:
  def __init__(self):
    self.size = GRID_SIZE
    self.cells = []
    self.surface = pg.display.set_mode((self.size * TILE_SIZE, self.size * TILE_SIZE))
    for row in range(self.size):
       for col in range(self.size):
          self.cells.append(Cell(row, col, None))
    self.empty_cells = self.cells.copy()
    self.filled_cells = []
   
  def draw(self):
    self.surface.fill(WHITE)
    for cell in self.cells:
      cell.draw(self)
    
  def cell_at(self, pos):
    row, col = pos[0] // TILE_SIZE, pos[1] // TILE_SIZE
    for cell in self.cells:
      if cell.row == row and cell.col == col:
        return cell
    return None

  def cells_in_row(self, row):
    cells = []
    for cell in self.cells:
      if cell.row == row:
        cells.append(cell)
    return cells

  def cells_in_col(self, col):
    cells = []
    for cell in self.cells:
      if cell.col == col:
        cells.append(cell)
    return cells
  
  def cells_in_diag_tl(self):
    cells = []
    for cell in self.cells:
      if cell.row == cell.col:
        cells.append(cell)
    return cells

  def cells_in_diag_tr(self):
    cells = []
    for cell in self.cells:
      if (cell.col + cell.row) == (self.size - 1):
        cells.append(cell)
    return cells

class Cell:
  def __init__(self, row, col, player):
    self.row = row
    self.col = col
    self.player = player

  def draw(self, grid):
    rect = (self.row * TILE_SIZE, self.col * TILE_SIZE, TILE_SIZE, TILE_SIZE)
    pg.draw.rect(grid.surface, BLACK , rect, 1)
    if self.player is None:
      return
    elif self.player.shape == 'circle':
      center = (self.row * TILE_SIZE + TILE_SIZE // 2, self.col * TILE_SIZE + TILE_SIZE // 2)
      pg.draw.circle(grid.surface,
                      self.player.color, 
                      center, TILE_SIZE // 2 - 4, 3)
    elif self.player.shape == 'cross':
      x, y = self.row * TILE_SIZE, self.col * TILE_SIZE
      pad = 12
      pg.draw.line(grid.surface, self.player.color, (x + pad, y + pad), (x + TILE_SIZE - pad, y + TILE_SIZE - pad), 3)
      pg.draw.line(grid.surface, self.player.color, (x + TILE_SIZE - pad, y + pad), (x + pad, y + TILE_SIZE - pad), 3)

class Player:
  def __init__(self, color, shape, ai=False):
    self.ai = ai
    self.cells = []
    self.color = color
    self.shape = shape

  def _has_streak(self, target):
    rows = {}
    cols = {}
    diag_tl = []
    diag_tr = []
    for cell in self.cells:
      rows[cell.row] = rows.get(cell.row, 0) + 1
      cols[cell.col] = cols.get(cell.col, 0) + 1
      if cell.row == cell.col:
        diag_tl.append(cell)
      if (cell.col + cell.row) == (target - 1):
        diag_tr.append(cell)

    
    has_complete_row = target in rows.values()
    has_complete_col = target in cols.values() 
    has_complete_diag = len(diag_tl) == target or len(diag_tr) == target
    
    
    return has_complete_row or has_complete_col or has_complete_diag
  
  def winning_moves(self, grid):
    target = grid.size - 1
    """returns empty cells that would make the player win if selected on next turn. `target` = grid size - 1 """

    lines = [grid.cells_in_row(i) for i in range(grid.size)]
    lines += [grid.cells_in_col(i) for i in range(grid.size)]
    lines += [grid.cells_in_diag_tl(), grid.cells_in_diag_tr()]

    moves = []
    for line in lines:
      mine = [c for c in line if c.player == self]
      empty = [c for c in line if c.player == None]
      if len(mine) == target and len(empty) == 1:
        moves.append(empty[0])
    return moves

class Game:
  def __init__(self):
    print('Initializing game: ')
    pg.init()
    pg.display.set_caption(TITLE)
    self.grid = Grid()
    self.playing = True
    self.player_turn = True
    self.player = Player(BLUE, 'circle', ai=False)
    self.ai = Player(RED, 'cross' , ai=True)


  def start(self):
    print('game.start: ')
    clock = pg.time.Clock()
    while self.playing:
      # clock.tick(FPS)
      for event in pg.event.get():
        if event.type == pg.QUIT:
          self.playing = False
          continue

        if self.completed_streak():
          self.playing = False
          continue

        if len(self.grid.empty_cells) <= 0:
          print ('Draw')
          self.playing = False
          continue
          
        if self.player_turn == True:
          self.on_player_click(event)
          continue
        else:
          self.play_ai_turn()
          

      self.grid.draw()
      pg.display.flip()
    pg.quit()

  def on_player_click(self, event):
    if event.type == pg.MOUSEBUTTONDOWN:
      cell = self.grid.cell_at(event.pos)
      if cell and cell.player == None:
        cell.player = self.player
        self.grid.empty_cells.remove(cell)
        self.grid.filled_cells.append(cell)
        self.player.cells.append(cell)
        self.player_turn = False

  def play_ai_turn(self):
    cell = self.pick_move(self.ai, self.player)    
    self.grid.empty_cells.remove(cell)
    self.grid.filled_cells.append(cell)
    self.ai.cells.append(cell)
    cell.player = self.ai
    self.player_turn = True

  def pick_move(self, player, opponent):
    # Pick winning cell if exists
    winning_moves = player.winning_moves(self.grid)
    if len(winning_moves) > 0:
      return self.select_random_cell(winning_moves)

    # Block opponent's winning cell if exists
    opponent_winning_moves = opponent.winning_moves(self.grid)
    if len(opponent_winning_moves) > 0:
      return self.select_random_cell(opponent_winning_moves)

    # Pick random cell  
    return self.select_random_cell(self.grid.empty_cells)

  def select_random_cell(self, cells):
    cell = random.choice(cells)
    return cell

  def completed_streak(self):
    if self.player._has_streak(self.grid.size):
      print("Player wins")
      return True
    elif self.ai._has_streak(self.grid.size):
      print("AI wins")
      return True

if __name__ == "__main__":
    game = Game()
    game.start()