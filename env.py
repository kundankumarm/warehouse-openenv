class WarehouseEnv:
    def __init__(self):
        self.reset()

    def reset(self, task="medium"):
        if task == "easy":
            self.orders = 2
        elif task == "medium":
            self.orders = 4
        else:
            self.orders = 6

        self.picked = 0
        self.packed = 0
        self.dispatched = 0
        self.errors = 0
        self.time = 0
        self.done = False

        return self.state()

    def state(self):
        return {
            "orders_total": self.orders,
            "picked": self.picked,
            "packed": self.packed,
            "dispatched": self.dispatched,
            "errors": self.errors,
            "time": self.time
        }

    def step(self, action):
        if self.done:
            return self.state(), 0, True

        reward = 0
        self.time += 1

        action_type = action.get("action_type")

        if action_type == "pick":
            if self.picked < self.orders:
                self.picked += 1
                reward += 1
            else:
                self.errors += 1
                reward -= 1

        elif action_type == "pack":
            if self.packed < self.picked:
                self.packed += 1
                reward += 2
            else:
                self.errors += 1
                reward -= 2

        elif action_type == "dispatch":
            if self.dispatched < self.packed:
                self.dispatched += 1
                reward += 5
            else:
                self.errors += 1
                reward -= 3

        else:
            reward -= 1

        if self.dispatched == self.orders:
            self.done = True
            reward += 10

        reward -= 0.05 * self.time

        return self.state(), reward, self.done

    def get_score(self):
        return round(self.dispatched / self.orders, 2)