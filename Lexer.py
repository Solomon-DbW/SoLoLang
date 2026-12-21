class Lexer:
    def __init__(self, text):
        self.text   = text
        self.idx    = 0
        self.tokens = []
        self.char   = self.text[self.idx]
        self.token  = None

    def tokenise(self):
        while self.idx < len(self.text):
            print(self.idx)
            self.idx += 1

lexer = Lexer("5 + 3")
lexer.tokenise()
