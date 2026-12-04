
class Registers:
    def __init__(self):
        self.value = 0

    def write(self, val):
        self.value = val

    def read(self):
        return self.value

    def setBit(self, bit):
        self.value = self.value|(1<<bit)

    def readBit(self,bit):
        return (self.value&(1<<bit))

    def clearBit(self,bit):
        self.value= (self.value&(~(1<<bit)&0xffff_ffff))