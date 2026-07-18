from enum import Enum
import time

#IMPORTANT, rn if you ever have to add another id for a new command or hardware device, you have to add it both here and in the arduino. Its annoying so I made a file that generates a c header file with the updated devices. thats not here tho because I wanted to keep it minimalistic
class Device(Enum):
    Stop = -1,
    FrontLeftDrive = 1,
    FrontRightDrive = 2,
    BackRightDrive = 3,
    BackLeftDrive = 4,
    Shoulder = 5,
    Elbow = 6,
    ClawDiffyRight = 7,
    ClawDiffyLeft = 8,
    Gripper = 9

class Arduino:
    NANO = "NANO"
    WINDOWS = "WINDOWS"
    SERIAL_PORTS = {
        NANO: '/dev/ttyACM0',
        WINDOWS : 'COM5'
    }
    TIMEOUT = 0.1
    serial = None
    connected = False
    def connect_arduino():
        Arduino.connected = False
        for key,value in Arduino.SERIAL_PORTS.items():
            if (Arduino.connected):
                return
            try:
                Arduino.serial = serial.Serial(value, 115200, timeout= Arduino.TIMEOUT)
                print(f"Connected to Arduino via {key}: {value}")
                Arduino.connected = True
                print(f"Arduino connected: {Arduino.connected}")
            except:
                Arduino.connected = False
        time.sleep(1.5)
    def send_command(command,read = False,override = False):
        if (not Arduino.connected and not override):
            print("Arduino not connected")
            return
        print("Command: ",command)
        encoded_command = (command + "\n").encode('utf-8')
        Arduino.serial.write(encoded_command)
        if read:
            raw_data = Arduino.serial.readline()
            decoded = raw_data.decode('utf-8').strip()
            print(decoded)
            return decoded

    def close():
        Arduino.serial.close()
        Arduino.connected = False
    def stop():
        Arduino.send_command(f"{Device.Stop.value},0")



class Motor:
    MAX_POWER = 255;
    def __init__(self,id):
        self.id = id
    def run(self,power):
        #power is -1 to 1 and gets translated to -255 to 255
        if (power < -1):
            power = -1
        if (power > 1):
            power = 1
        power = round(power * Motor.MAX_POWER)
        cmd = f'{id},{power}'
        Arduino.send_command(cmd)
    def stop():
        cmd = f'{id},{0}'
        Arduino.send_command(cmd)

class Stepper:
    pass