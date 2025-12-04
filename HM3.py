# class AirConditioner:
#     def __init__(self):
#         self.temp=24
#         self.state="OFF"
#         self.mode="COOL"
    
#     def on(self):
#         self.state="ON"
#         print("AC ON")
        
#     def off(self):
#         self.state="OFF"
#         print(" AC OFF")
        
#     def set_mode(self,m):
#         if m in ["Cool" , " Heat" , " Auto"]:
#             self.mode=m
#             print("MODE" , m)
#         else:
#             print("Invalied mode")
            
#     def inc(self):
#         self.temp +=1
#         print("Temp" ,self.temp)
        
#     def dec(self):
#         self.temp -=1
#         print(" Temp:" , self.temp)
            
#     def status(self):
#             print( self.state , self.mode , self.temp)
class AirConditioner:
    def __init__(self):
        self.temp = 24
        self.state = "OFF"
        self.mode = "Cool"

    def on(self):
        self.state = "ON"
        print("AC ON")

    def off(self):
        self.state = "OFF"
        print("AC OFF")

    def set_mode(self, m):
        m = m.strip().capitalize()
        if m in ["Cool", "Heat", "Auto"]:
            self.mode = m
            print("MODE:", m)
        else:
            print("Invalid mode")

    def inc(self):
        self.temp += 1
        print("Temp:", self.temp)

    def dec(self):
        self.temp -= 1
        print("Temp:", self.temp)

    def status(self):
        print("Status =>", "State:", self.state, "| Mode:", self.mode, "| Temp:", self.temp)
