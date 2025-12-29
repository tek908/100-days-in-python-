class Devise:
    def __init__(self,name,status):
        self.name = name
        self.status = status
    def toggle(self):
        self.status = not self.status
        print(f"{self.name} is now {'ON' if self.status else 'OFF'}.")
fan = Devise("FAN",False)
fan.toggle()