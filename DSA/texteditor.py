class Texteditor:
    def __init__(self):
        self.actions=[]

    def perform_action(self,action):
        self.actions.append(action)
        print("action performed:",action)
    def undo(self):
        if len(self.actions)==0:
            print("no actions performed")
        else:
            print("recent action deleted:",self.actions.pop())

    def latest_action(self):
        if len(self.actions)==0:
            print("no latest action")
        else:
            print("recent action:",self.actions[-1])

a = Texteditor()
a.perform_action("Type Hello")
a.perform_action("type Python")
a.perform_action("type java")
a.undo()
a.latest_action()
a.undo()
a.latest_action()
