from registers import Registers

class Device():
    def __init__(self):
        self.registers = {}

    def regiserGet(self,address):
        if address not in self.registers:
            self.registers[address]=Registers()
        return self.registers[address]
