class Lexer:
    def __init__ (self):
        self.tokens = ["DATATYPE", "IDENTIFIER", "ASSIGNMENT", "IF", "ELSE IF", "ELSE", "COLON", "ENDLINE", "INDENT", "PRINT", "LEFTBRACKET", "RIGHTBRACKET", "LEFTQUOT", "RIGHTQUOT"] # ENDLINE = ';', IDENTIFIER = variable name, INDENT = TAB or 4 spaces
        self.dataTypes = ["INT", "STRING", "DECIMAL"]

    def tokenise(self, inputText):
        self.tokens = []
        self.atSemiColon = False
        self.currentIndex = 0
        self.currentToken = ""
