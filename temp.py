import sys 

def tem(degrees):
     if degrees < 15:
           condition = "cold"
     elif degrees <=30 :
           condition = "warm"
     else:
           condition = "hot"
     return condition
if __name__ == "__main__":
     degrees =int(sys.argv[1])
     condition = tem(degrees)
     print("the temperature is", condition)