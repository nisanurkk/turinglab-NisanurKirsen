class Tape:
    
    def __init__(self, input_string="", blank_symbol="B"):
        
        self.tape = list(input_string)

        self.blank_symbol = blank_symbol
        
        self.head_position = 0

    def read(self):

        return self.tape[self.head_position]
    
    def move_right(self):

        self.head_position += 1


tape = Tape("1011")
print(tape.read())
tape.move_right()
print(tape.read())


