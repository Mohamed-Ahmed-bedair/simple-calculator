
import math
for i in range(3) :    
    def first_num():
        try:
            return float(input("Enter first number :  "))
        except ValueError:
            q =(input('invalid number if you want to enter the frist number again type (y),or exit'))
            if q == 'y':
                first_num() 
            else:
                exit()
    
    x = first_num()

    def second_num():
        try:
            return float(input("Enter second number :  "))
        except ValueError:
            q =(input('invalid number if you want to enter the second number again type (y),or exit'))
            if q == 'y':
                second_num() 
            else:
                exit()


    def sum(num1,num2):
        return  print(x, "+" , num2 ,"=",math.fsum([num1, num2]))  
       
    def multiply(num1,num2):
        return  print(x , "*", num2, "=" ,math.prod([num1, num2]))
     
    def devid(x,y):
        if y != 0:
          return print(x, "/" ,y ," = ",x/y)  
        else:
            q =(input('can not devid by ZER0 if you want to enter the second number again type (y),or exit'))
            if q == 'y':
               y = second_num()
               devid(x,y)  
            else:
                exit()
    
    def integer_divition(x,y):
        if y != 0:
          return print('''the integer_divition of''',x,"by",y," = ",x//y,),print(''' and the module =''',x%y)    
        else:
            q =(input('can not devid by ZER0 if you want to enter the second number again type (y),or exit'))
            if q == 'y':
               y = second_num()
               integer_divition(x,y)  
            else:
                exit()

    def module(x,y):
        if y != 0:
          return print(''' and the module =''',x%y) ,print('''the integer_divition of''',x,"by",y," = ",x//y,) 
        else:
            q =(input('can not devid by ZER0 if you want to enter the second number again type (y),or exit'))
            if q == 'y':
               y = second_num()
               module(x,y)  
            else:
                exit()
    
    def square(num):
        return  print("the square of (",x,") =",math.prod([num, num]))


    def the_power():
        try:
            return float(input("enter the power : "))
        except ValueError:
            q =(input('invalid number if you want to enter the power again type (y),or exit'))
            if q == 'y':
                the_power() 
            else:
                exit() 
  
    def power(num1,num2):
        return  print(x , "powered by" , num2 ,"=", math.pow(num1,num2))


    def square_root(num):
        return  print("square_root of (",x,")=",math.sqrt(num))


    def n_root():
        try:
            return  float(input("enter the_n_root : "))
        except ValueError:
            q =(input('invalid number if you want to enter the_n_root again type (y),or exit'))
            if q == 'y':
                n_root() 
            else:
                exit()  

    def n_sqroot(x,y) :
        if y!=0 :
            return print("the",y,"th root of ",x," =",math.pow(x,1/y))
        else :
            q =(input('can not devid by ZER0 if you want to enter the n_root number again type (y),or exit'))
            if q == 'y':
               y = n_root()
               n_sqroot(x,y)  
            else:
                exit()            

    def the_out_put():
        if z == "+":
            y = second_num()  
            return sum(x,y)

        elif z == "-":
            y = second_num()
            return print(x, z ,y ,"= ",x-y)        
    
        elif z == "*":
            y = second_num()
            return multiply(x,y)
    
        elif z == "/":
            y = second_num()    
            return devid(x,y)

        elif z == "integer_divition":
            y = second_num()
            return integer_divition(x,y)

        elif z == "module":
            y = second_num()
            return module(x,y)

        elif z == "square":
                return square(x)

        elif z == "power":
            y = the_power()
            return power(x,y)

        elif z == "square_root":
            return square_root(x)
  
        elif z == "n_th_root":
            y = n_root()
            return n_sqroot(x,y)

        else:
            exit()    


    def ops():
        allowed = ["+", "-", "*", "/", "integer_divition", "module", 
                "square", "power", "square_root", "n_th_root"]

        while True:  # keep asking until valid من chat GPT
            z = input('''Type the mathematical operator you need :-
                [ + , - , * , / , integer_divition , module , square , power , square_root , n_th_root ]: ''')

            if z in allowed:
                return z
            else:
                q = input('Invalid operator. Try again? (y to retry, any other key to exit): ')
                if q.lower() != 'y':
                    exit()          

    z = ops()
    o = the_out_put()
    print("--"*40)

