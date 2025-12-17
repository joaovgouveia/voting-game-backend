from app.src.vote import Vote

class Question:
    def __init__(self, text: str, nominees: list[str]):
        self.text = text
        self.vote = Vote(nominees)

    def vote(self, id: str):
        self.vote.add_vote(id)

    def get_winner(self) -> str:
        return self.vote.get_results()[0][1]