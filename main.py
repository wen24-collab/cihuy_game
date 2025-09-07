#project pertama python 

from lb import wellcome, akhir_program
from game import project
from tools import gamesukasuka

def pilihan_game():
    pilih_game = int(input(f'1 cihuy game:\n2 game suka suka:\nsilahkan pilih game: '))
    return pilih_game

def game():
    wellcome()
    game_pertama = pilihan_game()
    if game_pertama == 1:
        project.start()
    elif game_pertama == 2:
        gamesukasuka.gameke_2()
    elif game_pertama == 3:
         akhir_program()
    else:
        print("tolong pilih game")
       
    
if __name__ == "__main__":
    game()