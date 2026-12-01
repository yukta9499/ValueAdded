#ticket stack
class Ticketstack:
    def __init__(self):
        self.tickets = []

    def book_ticket(self,t_id):
        self.tickets.append(t_id)
        print(f'Ticket {t_id} booked')

    def cancel_ticket(self):
        if len(self.tickets)==0:
            print("No tickets to cancel")
        else:
            print(f"ticket {self.tickets.pop()} is deleted ")

    def search(self,t_id):
        if t_id in self.tickets:
            print(f'Ticket {t_id} found')
        else:
            print(f'Ticket {t_id} not found')

    def count(self):
        print(f'Total tickets: { len(self.tickets)}')

    def is_empty(self):
        if len(self.tickets)==0:
            print("The stack is empty")
        else:
            print("The stack is not empty")

    def display(self):
        if len(self.tickets)==0:
            print("No tickets to cancel")
        else:
            print(f'the ticlekts which are booked from new to old are: {self.tickets[::-1]}')
        

t = Ticketstack()
t.book_ticket(101)
t.book_ticket(102)
t.book_ticket(103)
t.book_ticket(104)
t.cancel_ticket()
t.display()
t.search(102)
t.search(105)
t.count()
t.is_empty()