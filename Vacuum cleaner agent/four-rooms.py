
class VacuumAgent:
    def __init__(self):
        self.location = 'A'
        self.rooms = {
            'A': 'dirty',
            'B': 'dirty',
            'C': 'dirty',
            'D': 'dirty'
        }

    def run(self):
        print("\n\n")
        print("Starting Vacuum Cleaner Agent")
        print("Initial Position:", self.location)
        print("Room Status:", self.rooms)

        order = ['A', 'B', 'D', 'C']

        for i, room in enumerate(order):
            self.location = room
            print("Vacuum is currently in room", room)

            if self.rooms[room] == 'dirty':
                print("Dirt found. Cleaning room", room)
                self.rooms[room] = 'clean'
                print("Cleaning completed for room", room)

            if i < len(order) - 1:
                print("Proceeding to next room:", order[i+1])

        print("All cleaning operations finished!")
        print("Final Room Status:", self.rooms)
        print("\n\n")

agent = VacuumAgent()
agent.run()
