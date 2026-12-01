
class BrowserHistory:
    def __init__(self):
        self.history = []

    def visit(self,website):
        self.history.append(website)
        print("visited website:",website)

    def back(self):
        if len(self.history)==0:
            print("No history")
        else:
            print("last visiter website:",self.history.pop())
    def current_page(self):
        if len(self.history)==0:
            print("it is empty")
        else:
            print("current website visited:",self.history[-1])

b = BrowserHistory()
b.visit("google.com")
b.visit("youtube.com")
b.visit("instagram.com")
b.current_page()
b.back()
b.back()
b.back()
b.current_page()