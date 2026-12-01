class PatientStack:
    def __init__(self):
        self.registrations=[]
    def register(self,p_id):
        self.registrations.append(p_id)
        print(f'registered patiend id:{p_id}')

    def discharge(self):
        if not self.registrations:
            print(f'no registrations to cancel')
        else:
            print(f'p_id of canceled patient:{self.registrations.pop()}')

    def peek(self):
        if not self.registrations:
            print(f'no registrations of patients')
        else:
            print(f'p_id of topmost one:{self.registrations[-1]}')

    def display(self):
        if not self.registrations:
            print("No registrations")
        else:
            print(f'top to bottom:{self.registrations[::-1]}')

    def search(self,p_id):
        if p_id in self.registrations:
            print(f'{p_id} Found')
        else:
            print("not found")

    def count(self):
        print(f'No of patients:{len(self.registrations)}')
    def is_empty(self):
        if len(self.registrations)==0:
            print("there are no patients")
        else:
            print("There are patients")

p = PatientStack()
p.register(101)
p.register(102)
p.register(103)
p.register(104)
p.register(105)
p.display()
p.discharge()
p.search(102)
p.count()
p.peek()
p.is_empty()