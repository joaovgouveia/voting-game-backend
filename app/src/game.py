from app.src.question import Question
from app.src.player import Player

class Game:
    def __init__(self):
        self.state = "ON_LOBY"
        self.players = {}
        self.player_list
        self.rounds = []
        self.closed_rounds = []
        self.closed_results = []
        self.current_result = None
        self.current_round = None

    def add_player(self, id: str, name: str):
        if self.state != "ON_LOBY":
            raise RuntimeError("The game already started")
        
        if id not in self.players:
            self.players[id] = Player(id, name)
            self.player_list.append(id)

    def start_match(self):
        self.next_state()
        
    def next_round(self):
        self.state = "VOTING"
        self.current_round = self.rounds.pop(0)

    def finish_round(self):
        self.state = "WAITING"
        self.closed_rounds.append(self.current_round)
    
    def next_result(self):
        self.state = "RESULTS"
        if not self.closed_rounds:
            self.end_game(self)
            return
        self.current_result = self.closed_results.pop(0)
        
    def end_game(self):
        self.state = "FINISHED"

    def next_state(self):
        match self.state:
            case "ON_LOBY":
                self.start_match()
            case "WAITING":
                if self.rounds:
                    self.next_round()
                else:
                    self.next_result()
            case "VOTING":
                self.finish_round()
            case "RESULTS":
                self.next_result()
            case _:
                return


