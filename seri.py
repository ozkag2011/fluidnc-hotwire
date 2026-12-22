import serial, sys, time
p = serial.Serial()
p.port, p.baudrate, p.timeout = "/dev/ttyUSB0", 115200, 0.2
p.dtr = False; p.rts = False; p.open()
p.rts = True; time.sleep(0.2); p.rts = False   # reset
def oku(s):
    end = time.time() + s
    while time.time() < end:
        sys.stdout.write(p.read(4096).decode("utf-8", "replace"))
oku(6)
for c in sys.argv[1:]:
    print("\n>>> " + c); p.write((c + "\n").encode()); oku(3)
