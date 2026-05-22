import sys

from machines.flip_machine import transitions as flip_transitions
from machines.increment_machine import transitions as increment_transitions
from machines.cleaner_machine import transitions as cleaner_transitions
from machines.even_checker_machine import transitions as even_transitions
class TuringMachine:

    def __init__(self, transitions):

        self.current_state = "q0"
        self.accept_state = "q_accept"
        self.reject_state = "q_reject"

        self.transitions = transitions

        self.tape = Tape("1010")

    def step(self):

        current_symbol = self.tape.read()

        print("\n--- STEP ---")
        print("State: ", self.current_state)
        print("Okunan: ", current_symbol)
        print("Tape: ", self.tape.tape)


        key = (self.current_state, current_symbol)

        if key in self.transitions:

            new_state, write_symbol, move_direction = self.transitions[key]

            print("Yeni State: ", new_state)
            print("Yazılan: ", write_symbol)
            print("Yön: ", move_direction)


            self.tape.write(write_symbol)

            self.current_state = new_state


            if move_direction == "R":

                self.tape.move_right()

            elif move_direction == "L":

                self.tape.move_left() 

        else: 

            print("Transition bulunamadı. Makine Durdu.")
            self.current_state = self.reject_state

    def run(self, max_steps=10):

        step_count = 0

        while (
            step_count < max_steps
            and self.current_state != self.accept_state
            and self.current_state != self.reject_state
        ): 
            
            self.step()

            step_count += 1




class Tape: 
    
    def __init__(self, input_string="", blank_symbol="B"):
        
        self.tape = list(input_string)

        self.blank_symbol = blank_symbol
        
        self.head_position = 0

    def read(self):

        return self.tape[self.head_position]
    

    def write(self, symbol):

        self.tape[self.head_position] = symbol


    def move_right(self):

        self.head_position += 1

        if self.head_position >= len(self.tape):

            self.tape.append(self.blank_symbol) 

    def move_left(self):

       if self.head_position == 0:
           
           self.tape.insert(0, self.blank_symbol)

       else: 

           self.head_position -= 1


machine_name = sys.argv[1]


if machine_name == "flip":

    transitions = flip_transitions
    input_string = "1011"

elif machine_name == "increment":

    transitions = increment_transitions
    input_string = "111"

elif machine_name == "cleaner":

    transitions = cleaner_transitions
    input_string = "101001"

elif machine_name == "even":

    transitions = even_transitions
    input_string = "1010"

else:

    print("Gecersiz machine secimi")
    exit()


tm = TuringMachine(transitions)

tm.tape = Tape(input_string)

print("Başlangıç: ", tm.tape.tape)

tm.run()

print("Son: ", tm.tape.tape)

print("State: ", tm.current_state)








