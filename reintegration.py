import os
"""
This file helps me for training 
        after several weeks without coding
"""

class Gamer:
    def __init__(self, favorite_game, level_in_fav_game, game_played_list = []):
        self.game_played_list = game_played_list
        
        if favorite_game in self.game_played_list:
            self.favorite_game = favorite_game
        else:
            self.favorite_game = "not in game list"

        self.level_in_fav_game = level_in_fav_game



    def show_info(self):
        print("game list: ", self.game_played_list)
        print("fav game: ", self.favorite_game)
        print("level in fav game: ", self.level_in_fav_game)



player_one = Gamer( "naruto", 95, ["tekken", "football", "naruto", "COD", "NFS"],)

player_one.show_info()

os.system('pause')