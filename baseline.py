from env import WarehouseEnv

def run_baseline():
    results = {}

    for task in ["easy", "medium", "hard"]:
        env = WarehouseEnv()
        state = env.reset(task)
        done = False

        while not done:
            if state["picked"] < state["orders_total"]:
                action = {"action_type": "pick"}
            elif state["packed"] < state["picked"]:
                action = {"action_type": "pack"}
            else:
                action = {"action_type": "dispatch"}

            state, _, done = env.step(action)

        results[task] = env.get_score()

    return results