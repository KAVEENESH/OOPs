class equation:
    def __init__(self,a):
        self.a=a
    def intro(self):
        return  "HI!! I am ",self.a
    def intr(self,c,d):
        return  "i can solve",c,"x",d,"which is",c*d
guy=equation('quentin')
c=int(input("give number"))
d=int(input("give another number"))
print(guy.intro)
print(guy.intr(c,d))