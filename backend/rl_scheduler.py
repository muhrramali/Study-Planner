import random

class StudyPlannerRL:
    def __init__(self, topics, total_days):
        self.topics = topics
        self.total_days = total_days
        self.q_table = {}

    def _get_state(self, day):
        return f"day_{day}"

    def _get_possible_actions(self):
        return self.topics

    def _get_reward(self, feedback):
        return 1 if feedback == "Good" else -1

    def update_q_table(self, state, action, reward):
        key = (state, action)
        current_q = self.q_table.get(key, 0)
        self.q_table[key] = current_q + 0.1 * (reward - current_q)

    def generate_plan(self):
        plan = {}
        for day in range(1, self.total_days + 1):
            state = self._get_state(day)
            actions = self._get_possible_actions()
            best_action = random.choice(actions)
            plan[day] = best_action
        return plan