# # # # # # class Stack:
# # # # # #     def __init__(self):
# # # # # #         self.stack =[]

# # # # # #     def push(self,data):
# # # # # #         self.stack.append(data)
# # # # # #         print("inserted:",data)

# # # # # #     def pop(self,data):
# # # # # #         if len(self.stack)==0:
# # # # # #             print("stacck is empty")
# # # # # #         else:
# # # # # #             print("deleted:",self.stack.pop())

# # # # # #     def peek(self,data):
# # # # # #         if len(self.stack)==0:
# # # # # #             print("stack is empty")
# # # # # #         else:
# # # # # #             print(self.stack[-1])


# # # # # # s = Stack()
# # # # # # s.push(10)
# # # # # # s.push(20)
# # # # # # s.push(30)
# # # # # # print(s.stack)
# # # # # # s.pop(30)
# # # # # # print(s.stack)
# # # # # # s


# # # # # class Stack:
# # # # #     def __init__(self):
# # # # #         self.stack=[]

# # # # #     def push(self,data):
# # # # #         self.stack.append(data)
# # # # #         print("inserted:",data)

# # # # #     def pop(self,data):
# # # # #         if len(self.stack)==0:
# # # # #             print("stack is empty")
# # # # #         else:
# # # # #             print("deleted:",self.stack.pop())

# # # # #     def peek(self):
# # # # #         if len(self.stack)==0:
# # # # #             print("its is empty")
# # # # #         else:
# # # # #             print("top element:",self.stack[-1])

# # # # # s = Stack()
# # # # # s.push(1)
# # # # # s.push(2)
# # # # # s.push(3)
# # # # # s.push(4)
# # # # # print(s.stack)
# # # # # s.pop(3)
# # # # # print(s.stack)
# # # # # s.peek()


# # # # class BrowserHistory:
# # # #     def __init__(self):
# # # #         self.history = []

# # # #     def visit(self,website):
# # # #         self.history.append(website)
# # # #         print("visited website:",website)

# # # #     def back(self):
# # # #         if len(self.history)==0:
# # # #             print("No history")
# # # #         else:
# # # #             print("last visiter website:",self.history.pop())
# # # #     def current_page(self):
# # # #         if len(self.history)==0:
# # # #             print("it is empty")
# # # #         else:
# # # #             print("current website visited:",self.history[-1])

# # # # b = BrowserHistory()
# # # # b.visit("google.com")
# # # # b.visit("youtube.com")
# # # # b.visit("instagram.com")
# # # # b.current_page()
# # # # b.back()
# # # # b.back()
# # # # b.back()
# # # # b.current_page()


# # # class Texteditor:
# # #     def __init__(self):
# # #         self.actions=[]

# # #     def perform_action(self,action):
# # #         self.actions.append(action)
# # #         print("action performed:",action)
# # #     def undo(self):
# # #         if len(self.actions)==0:
# # #             print("no actions performed")
# # #         else:
# # #             print("recent action deleted:",self.actions.pop())

# # #     def latest_action(self):
# # #         if len(self.actions)==0:
# # #             print("no latest action")
# # #         else:
# # #             print("recent action:",self.actions[-1])

# # # a = Texteditor()
# # # a.perform_action("Type Hello")
# # # a.perform_action("type Python")
# # # a.perform_action("type java")
# # # a.undo()
# # # a.latest_action()
# # # a.undo()
# # # a.latest_action()


# # #ticket stack
# # class Ticketstack:
# #     def __init__(self):
# #         self.tickets = []

# #     def book_ticket(self,t_id):
# #         self.tickets.append(t_id)
# #         print(f'Ticket {t_id} booked')

# #     def cancel_ticket(self):
# #         if len(self.tickets)==0:
# #             print("No tickets to cancel")
# #         else:
# #             print(f"ticket {self.tickets.pop()} is deleted ")

# #     def search(self,t_id):
# #         if t_id in self.tickets:
# #             print(f'Ticket {t_id} found')
# #         else:
# #             print(f'Ticket {t_id} not found')

# #     def count(self):
# #         print(f'Total tickets: { len(self.tickets)}')

# #     def is_empty(self):
# #         if len(self.tickets)==0:
# #             print("The stack is empty")
# #         else:
# #             print("The stack is not empty")

# #     def display(self):
# #         if len(self.tickets)==0:
# #             print("No tickets to cancel")
# #         else:
# #             print(f'the ticlekts which are booked from new to old are: {self.tickets[::-1]}')
        

# # t = Ticketstack()
# # t.book_ticket(101)
# # t.book_ticket(102)
# # t.book_ticket(103)
# # t.book_ticket(104)
# # t.cancel_ticket()
# # t.display()
# # t.search(102)
# # t.search(105)
# # t.count()
# # t.is_empty()


# class PatientStack:
#     def __init__(self):
#         self.registrations=[]
#     def register(self,p_id):
#         self.registrations.append(p_id)
#         print(f'registered patiend id:{p_id}')

#     def discharge(self):
#         if not self.registrations:
#             print(f'no registrations to cancel')
#         else:
#             print(f'p_id of canceled patient:{self.registrations.pop()}')

#     def peek(self):
#         if not self.registrations:
#             print(f'no registrations of patients')
#         else:
#             print(f'p_id of topmost one:{self.registrations[-1]}')

#     def display(self):
#         if not self.registrations:
#             print("No registrations")
#         else:
#             print(f'top to bottom:{self.registrations[::-1]}')

#     def search(self,p_id):
#         if p_id in self.registrations:
#             print(f'{p_id} Found')
#         else:
#             print("not found")

#     def count(self):
#         print(f'No of patients:{len(self.registrations)}')
#     def is_empty(self):
#         if len(self.registrations)==0:
#             print("there are no patients")
#         else:
#             print("There are patients")

# p = PatientStack()
# p.register(101)
# p.register(102)
# p.register(103)
# p.register(104)
# p.register(105)
# p.display()
# p.discharge()
# p.search(102)
# p.count()
# p.peek()
# p.is_empty()
    