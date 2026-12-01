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









    