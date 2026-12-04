
class Pll:
    def __init__(self,*,refClk,mult,div):
        self.refClk=refClk
        self.mult=mult
        self.div=div

    def vcoclkOut(self):
        return self.refClk*self.mult/self.div
