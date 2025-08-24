class ASim:
    def __init__(self):
        self.states = list()
        self.symbols = ""
        self.ftrans = list()
    
    def __str__(self):
        txt = "{Q=["
        first = True
        for state in self.states:
            if first:
                txt += (state[0] + "(")
                txt += "F)" if state[1] else ")"
                first = False
            else:
                txt += (", " + state[0] + "(")
                txt += "F)" if state[1] else ")"
        txt += ("]; S=\"" + str(self.symbols) + "\"; D=")
        for ii in range(len(self.ftrans)):
            for sym in self.symbols:
                txt += ("[(" + self.states[ii][0] + ", " + sym + ") -> " + self.states[self.ftrans[ii][sym]][0] + "]; ")
        return txt[:-2] +"}"
    
    def setStates(self, states:dict, initState:str):
        self.states.append((initState, states[initState]))
        for state in states:
            if state != initState:
                self.states.append((state, states[state]))

    def setSymbols(self, sym:str):
        self.symbols = sym

    def setTrans(self, ftrans:dict):
        staMap = dict()
        for ii in range(len(self.states)):
            staMap[self.states[ii][0]] = ii
        #print(staMap)
        for state in self.states:
            staSym = dict()
            for ii in range(len(self.symbols)):
                if (state[0], ii) in ftrans:
                    staSym[self.symbols[ii]] = staMap[ftrans[(state[0], ii)]]
                else:
                    print("ERROR: fungsi transisi", (state[0], ii), " tidak ada")
            self.ftrans.append(staSym)
    
    def trans(self, strIn:str, nowState):
        print(self.states[nowState], strIn)
        if strIn == "":
            return nowState
        else:
            return self.trans(strIn[1:], self.ftrans[nowState][strIn[0]])

    def run(self, strIn:str):
        return self.states[self.trans(strIn, 0)][1]