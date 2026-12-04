from device import Device

dut = Device()

while(True):
    cmd=input("serdes>")

    if cmd == "exit":
        break

    parts= cmd.split(" ")
    if parts[0] == "write":
        addr=int(parts[1],16)
        value=int(parts[2])
        dut.regiserGet(addr).write(value)

    if parts[0]== "read":
        addr=int(parts[1],16)
        print(dut.regiserGet(addr).read())



