# # # class Stack:
# # #     def __init__(self):
# # #         self.stack =[]

# # #     def push(self,data):
# # #         self.stack.append(data)
# # #         print("inserted:",data)

# # #     def pop(self,data):
# # #         if len(self.stack)==0:
# # #             print("stacck is empty")
# # #         else:
# # #             print("deleted:",self.stack.pop())

# # #     def peek(self,data):
# # #         if len(self.stack)==0:
# # #             print("stack is empty")
# # #         else:
# # #             print(self.stack[-1])


# # # s = Stack()
# # # s.push(10)
# # # s.push(20)
# # # s.push(30)
# # # print(s.stack)
# # # s.pop(30)
# # # print(s.stack)
# # # s


# # class Stack:
# #     def __init__(self):
# #         self.stack=[]

# #     def push(self,data):
# #         self.stack.append(data)
# #         print("inserted:",data)

# #     def pop(self,data):
# #         if len(self.stack)==0:
# #             print("stack is empty")
# #         else:
# #             print("deleted:",self.stack.pop())

# #     def peek(self):
# #         if len(self.stack)==0:
# #             print("its is empty")
# #         else:
# #             print("top element:",self.stack[-1])

# # s = Stack()
# # s.push(1)
# # s.push(2)
# # s.push(3)
# # s.push(4)
# # print(s.stack)
# # s.pop(3)
# # print(s.stack)
# # s.peek()


# class BrowserHistory:
#     def __init__(self):
#         self.history = []

#     def visit(self,website):
#         self.history.append(website)
#         print("visited website:",website)

#     def back(self):
#         if len(self.history)==0:
#             print("No history")
#         else:
#             print("last visiter website:",self.history.pop())
#     def current_page(self):
#         if len(self.history)==0:
#             print("it is empty")
#         else:
#             print("current website visited:",self.history[-1])

# b = BrowserHistory()
# b.visit("google.com")
# b.visit("youtube.com")
# b.visit("instagram.com")
# b.current_page()
# b.back()
# b.back()
# b.back()
# b.current_page()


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
