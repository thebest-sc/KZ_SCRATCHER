from game.game_planner import GamePlanner

class Planner:
    def __init__(self, brain=None):
        self.brain = brain
        self.fallback = GamePlanner()

    def create_plan(self, prompt):
        if self.brain:
            try:
                return self.fallback.normalize(self.brain.plan(prompt), prompt)
            except Exception:
                pass
        return self.fallback.plan(prompt)
