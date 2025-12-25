import asyncio

class Monster:
    def __init__(self, name, position, interval, strength):
        self.name = name
        self.position = position
        self.interval = interval
        self.strength = strength
        self.is_alive = True

    async def run(self, start_sync, end_sync):
        step_counter = 0
        while True:
            await start_sync.wait()
            step_counter += 1
            if step_counter == self.interval:
                self.position += 1
                step_counter = 0
            await end_sync.wait()

async def game(monsters, start_sync, end_sync, rounds):
    for _ in range(rounds):
        await start_sync.wait()
        await end_sync.wait()

        active_monsters = [m for m in monsters if m.is_alive]
        if not active_monsters:
            return "All dead"

        collision = None
        for i, monster1 in enumerate(active_monsters[:-1]):
            if collision:
                break
            for monster2 in active_monsters[i + 1:]:
                if monster1.position == monster2.position:
                    collision = [monster1, monster2]
                    break

        if collision:
            monster1, monster2 = collision
            if monster1.strength == monster2.strength:
                monster1.is_alive = False
                monster2.is_alive = False
            elif monster1.strength > monster2.strength:
                monster1.strength -= monster2.strength
                monster2.is_alive = False
            else:
                monster2.strength -= monster1.strength
                monster1.is_alive = False

        if len(active_monsters) < 2:
            break

    survivors = [m for m in monsters if m.is_alive]
    if not survivors:
        return "All dead"
    elif survivors != monsters:
        return ", ".join([m.name for m in survivors])
    else:
        return "All flee"

