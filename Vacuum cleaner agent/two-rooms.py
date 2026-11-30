
class VacuumAgent:
    def __init__(self):
        self.location = 'A'
        self.rooms = {'A': 'dirty', 'B': 'dirty'}

    def run(self):
        print("\n\n")
        print("Starting Vacuum Cleaner Agent")
        print("Current Position:", self.location)
        print("Room Status:", self.rooms)

        while 'dirty' in self.rooms.values():
            if self.rooms[self.location] == 'dirty':
                print("Dirt detected in", self.location)
                print("Activating vacuum...")
                self.rooms[self.location] = 'clean'
                print(self.location, "is now clean.")

            if 'dirty' in self.rooms.values():
                self.location = 'B' if self.location == 'A' else 'A'
                print("Moving vacuum to", self.location)

        print("Cleaning task completed successfully!")
        print("Final Room Status:", self.rooms)
        print("\n\n")

agent = VacuumAgent()
agent.run()
