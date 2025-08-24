import fasclass
import sys
import re

def unique_characters_string_ordered(input_string):
    unique_chars = []
    for char in input_string:
        if char not in unique_chars:
            unique_chars.append(char)
    return "".join(unique_chars)

def isUniqueStr(s:str):
    return s == set(s)

def createAutomata(fileName):
    # readState adalah flag penanda apakah sebuah perintah sudah pernah ditulis atau belum
    # bit pertama untuk perintah yang diawali Q (definisi dari himpunan state)
    # bit kedua untuk perintah yang diawali S (definisi dari himpunan simbol)
    # bit ketiga untuk perintah yang diawali I (definisi dari state awal (init state))
    # bit keempat untuk perintah yang diawali F (definisi dari himpunan state akhir (finish state))
    readState = 0

    fd = open(fileName)
    ii = 0
    
    isError = False
    states = dict()
    initState = ""
    symbols = ""
    fTrans = dict()
    asim = fasclass.ASim()
    for line in fd:
        ii += 1
        # string dibagi dua menjadi token pertama dan text sisanya
        tokens = line.strip().split(maxsplit=1)
        #print("Line:", ii, " | ", tokens)
        if tokens[0] == 'Q':
            if (readState & 1) != 1:
                readState += 1
                qtoks = tokens[1].split(",")
                for tok in qtoks:
                    key = tok.strip()
                    #print(key)
                    if key in states:
                        print("ERROR: Nama State harus unik")
                        isError = True
                        break
                    else:
                        states[key] = False
                #print("Generate states", states)
            else:
                print("ERROR: Double line of Q")
                break
        elif tokens[0] == 'S':
            if (readState & 2) != 2:
                readState += 2
                symbols = re.sub(r"\s+", "", tokens[1].strip())
                buf = set(symbols)
                #print(symbols, buf, tokens[1])
                if len(symbols) != len(buf):
                    print("ERROR: Simbol harus unik")
                    break
                #print("Generate symbol", symbols)
            else:
                print("ERROR: Double line of S")
                break
        elif tokens[0] == 'I':
            if (readState & 1) == 0:
                print("ERROR: Perintah ini (I) harus ditulis setelah perintah Q")
                break
            if (readState & 4) != 4:
                readState += 4
                iToks = tokens[1].strip().split()
                if len(iToks) == 1:
                    if iToks[0] in states:
                        initState = iToks[0]
                    else:
                        print("ERROR: Nama State belum didefinisikan di Q")
                        break
                else:
                    print("ERROR: State awal hanya boleh ada satu buah")
                    break
                #print("Set Init State", initState)
            else:
                print("ERROR: Double line of I")
                break
        elif tokens[0] == 'F':
            if (readState & 1) == 0:
                print("ERROR: Perintah ini (F) harus ditulis setelah perintah Q")
                break
            if (readState & 8) != 8:
                readState += 8
                ftoks = tokens[1].split(",")
                for tok in ftoks:
                    key = tok.strip()
                    #print(key)
                    if key in states:
                        states[key] = True
                    else:
                        print("ERROR: Nama State belum didefinisikan di Q")
                        isError = True
                        break
                #print("Set Finish States", states)
            else:
                print("ERROR: Double line of F")
                break
        else:
            if readState != 15:
                print("ERROR: baris definisi belum lengkap")
                if (readState & 1 == 0):
                    print("       Belum ada definisi himpunan state (Q)")
                if (readState & 2 == 0):
                    print("       Belum ada definisi himpunan simbol (S)")
                if (readState & 4 == 0):
                    print("       Belum ada definisi state awal (I)")
                if (readState & 8 == 0):
                    print("       Belum ada definisi himpunan state akhir (F)")
                break
            if tokens[0] in states:
                ftrantoks = tokens[1].strip("{}").split(";")
                #print(ftrantoks)
                if len(ftrantoks) == len(symbols):
                    for jj in range(len(symbols)):
                        buf = ftrantoks[jj].strip()
                        #print(buf)
                        if buf in states:
                            fTrans[(tokens[0],jj)] = buf
                        else:
                            print("ERROR: Fungsi:", (tokens[0],jj), " tidak menuju ke state yang ada")
                            isError = True
                            break
                    if isError:
                        break
                else:
                    print("ERROR: Belum semua SIMBOL digunakan pada fungsi translasi state:", tokens[0])
                    break
            #print("transition function", fTrans)
        if isError:
            break

    asim.setStates(states, initState)
    asim.setSymbols(symbols)
    asim.setTrans(fTrans)

    print(asim)
    fd.close()
    
    return asim

# main function
def main():
    if len(sys.argv) > 1:
        #print("Load file")
        myAutomata = createAutomata(sys.argv[1])
        strInput = "0001001111100"
        print(strInput + " -> " + ("DITERIMA" if myAutomata.run(strInput) else "DITOLAK"))
    else:
        print("ERROR: No input file!!!")
        return -1

if __name__=="__main__":
    main()