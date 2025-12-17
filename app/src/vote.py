class Vote:
    def __init__(self, nominees: str):
        self.vote_map = {id: 0 for id in nominees}

    def add_vote(self, id: str):
        if id not in self.vote_map.keys(): raise IndexError("Id not found")
        self.vote_map[id] += 1

    def get_results(self) -> list[tuple[str, int]]:
        results = [(id, value) for id, value in self.vote_map.items()]
        results.sort(key=lambda x: x[1])
        return results

