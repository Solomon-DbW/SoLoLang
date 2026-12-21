class Lexer:
    digits = "012345566789"

    def __init__(self, text):
        self.text   = text
        self.idx    = 0
        self.tokens = []
        self.char   = self.text[self.idx]
        self.token  = None

    def tokenise(self):
        while self.idx < len(self.text):
            if self.char in Lexer.digits:
                self.token = self.extract_number()
            # print(self.idx)
            # self.idx += 1

    def extract_number(self):
        number = ""

        while (self.char in Lexer.digits) and (self.idx < len(self.text)):
            number += self.char
            self.idx += 1
            self.char = self.text[self.idx]

lexer = Lexer("5885 + 3")
lexer.tokenise()
