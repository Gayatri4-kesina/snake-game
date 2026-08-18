import curses
import subprocess
import random

class Player:
   def __init__(self,username,size):
     self.username=username
     self.size=size

class Game:
  def __init__(self,player):
     self.player=player
     self.display=[["-" for _ in range(self.player.size)] for _ in range(self.player.size)]
     self.moves=0
     self.t_row=0
     self.t_col=0
     self.struct=[[self.t_row,self.t_col]]
     self.moves=0


  def draw(self,stdscr):
    stdscr.clear()
    stdscr.refresh()
    rows=int((subprocess.run(["tput","lines"],capture_output=True,text=True)).stdout.strip())
    cols=int((subprocess.run(["tput","cols"],capture_output=True,text=True)).stdout.strip())
    try:
      for r in range(self.player.size):
        for c in range(self.player.size):
          stdscr.refresh()
          if r == 0 and c == 0:
             stdscr.addstr(r,c,self.display[r][c])
             curses.curs_set(1)
          else:
             stdscr.addstr(r,c,self.display[r][c])

    except curses.error as e:
        pass
    
  def food_spawning(self,stdscr):
      row=random.randint(0,self.player.size-1)
      col=random.randint(0,self.player.size-1)
      stdscr.addstr(row,col,"*",curses.A_BLINK)
      return row,col
         
  def movement(self,stdscr,f_row,f_col):
    curses.curs_set(0)

    while True:

        key = stdscr.getch()

        new_row = self.t_row
        new_col = self.t_col

        if key == curses.KEY_UP:
            new_row -= 1

        elif key == curses.KEY_DOWN:
            new_row += 1

        elif key == curses.KEY_LEFT:
            new_col -= 1

        elif key == curses.KEY_RIGHT:
            new_col += 1

        else:
            continue

        # Boundary check
        if not (0 <= new_row < self.player.size and
                0 <= new_col < self.player.size):
            continue

        # Update head position
        self.t_row = new_row
        self.t_col = new_col

        # Add new head
        self.struct.append([self.t_row, self.t_col])

        # Food eaten
        if f_row == self.t_row and f_col == self.t_col:

            for i in range(len(self.struct)):
                if i == 0:
                    stdscr.addstr(
                        self.struct[i][0],
                        self.struct[i][1],
                        "<"
                    )
                elif i == len(self.struct) - 1:
                    stdscr.addstr(
                        self.struct[i][0],
                        self.struct[i][1],
                        ">"
                    )
                else:
                    stdscr.addstr(
                        self.struct[i][0],
                        self.struct[i][1],
                        "@"
                    )

            stdscr.refresh()
            continue

        # Didn't eat food -> remove tail
        tail_row, tail_col = self.struct.pop(0)

        stdscr.addstr(tail_row, tail_col, "-")

        # Draw new head
        stdscr.addstr(self.t_row, self.t_col, ">")

        stdscr.refresh()
"""
    #stdscr.nodelay(True)
    #last_key=curses.KEY_UP
    curses.curs_set(1)
    while True:
       key=stdscr.getch()
       #if key != -1:
          #last_key=key
       #else:
          #key=last_key

       if key == curses.KEY_UP and self.t_row > 0:
          self.t_row -= 1
          self.struct.append([self.t_row,self.t_col])
          if len(self.struct) == 2:
             stdscr.addstr(self.struct[1][0],self.struct[1][1],">")
             stdscr.addstr(self.struct[0][0],self.struct[0][1],"<")
             continue
          elif f_row==self.t_row and f_col==self.t_col:
             for i in range(len(self_struct)):
                 if i == 0:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],"<")
                 elif i == len(self.struct)-1:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],">")
                 else:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],"@")

             continue
          else:
            if 0 < self.struct[0][0] < self.player.size and 0 < self.struct[0][1] < self.player.size:
                 stdscr.addstr(self.struct[0][0],self.struct[0][1],"-")
            self.struct.pop(0) 
       if key == curses.KEY_DOWN and self.t_row < self.player.size:
          self.t_row += 1
          self.struct.append([self.t_row,self.t_col])
          if len(self.struct) == 2:
             stdscr.addstr(self.struct[1][0],self.struct[1][1],">")
             stdscr.addstr(self.struct[0][0],self.struct[0][1],"<")

             continue
          elif f_row==self.t_row and f_col==self.t_col:
             for i in range(len(self.struct)):
                 if i == 0:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],"<")
                 elif i == len(self.struct)-1:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],">")
                 else:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],"@")

             continue
          else:
            if 0 < self.struct[0][0] < self.player.size and 0 < self.struct[0][1] < self.player.size:
               stdscr.addstr(self.struct[0][0],self.struct[0][1],"-")
            self.struct.pop(0)
       if key == curses.KEY_LEFT and self.t_col > 0:
          self.t_col -= 1
          self.struct.append([self.t_row,self.t_col])
          if len(self.struct) == 2:
             stdscr.addstr(self.struct[1][0],self.struct[1][1],">")
             stdscr.addstr(self.struct[0][0],self.struct[0][1],"<")

             continue
          elif f_row==self.t_row and f_col==self.t_col:
             for i in range(len(self.struct)):
                 if i == 0:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],"<")
                 elif i == len(self.struct)-1:
                    stdscr.addstr(self.struct[i][0],self.struct[i][1],">")
                 else:
                     stdscr.addstr(self.struct[i][0],self.struct[i][1],"@")

             continue
          else:
            if 0 < self.struct[0][0] < self.player.size and 0 < self.struct[0][1] < self.player.size:
               stdscr.addstr(self.struct[0][0],self.struct[0][1],"-")
            self.struct.pop(0)
       if key == curses.KEY_RIGHT and self.t_col < self.player.size:
          self.t_col += 1
          self.struct.append([self.t_row,self.t_col])
          if len(self.struct) == 2:
             stdscr.addstr(self.struct[1][0],self.struct[1][1],">")
             stdscr.addstr(self.struct[0][0],self.struct[0][1],"<")
             continue
          elif f_row==self.t_row and f_col==self.t_col:
             for i in range(len(self_struct)):
                if i == 0:
                   stdscr.addstr(self.struct[i][0],self.struct[i][1],"<")
                elif i == len(self.struct)-1:
                   stdscr.addstr(self.struct[i][0],self.struct[i][1],">")
                else:
                   stdscr.addstr(self.struct[i][0],self.struct[i][1],"@")
             continue
          else:
            if 0 < self.struct[0][0] < self.player.size and 0 < self.struct[0][1] < self.player.size:
               stdscr.addstr(self.struct[0][0],self.struct[0][1],"-")
            self.struct.pop(0)"""
  def start(self,stdscr):
    self.draw(stdscr)
    f_row,f_col = self.food_spawning(stdscr)
    stdscr.addstr(0,0,">")
    self.movement(stdscr,f_row,f_col)


      



def main(stdscr):
  curses.curs_set(0)
  def take_input():
     stdscr.addstr(0,0,"Enter your name:")
     stdscr.refresh()
     username=stdscr.getstr().decode()

     stdscr.addstr(0,0,"Enter your desired size of the grid:")
     stdscr.refresh()
     size=stdscr.getstr().decode()
     return username,int(size)
     
  username,size=take_input()
  player=Player(username,size)

  game1=Game(player)
  game1.start(stdscr)

  stdscr.getch()

curses.wrapper(main)
