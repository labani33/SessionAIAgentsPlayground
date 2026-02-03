



def great(name):#name==parameter like empty box
    print("hey",name)

great("Labani")#"labani"==argument like empty box value


#calculate the price of a product

def cal_price(unit_price,quantity):
    print(unit_price*quantity)

cal_price(300,3)

def add(a,b):
    sum=a+b
    return sum
add(2,3)
def sub(a,b):
    diff=a-b
    print(diff)

sum=add(2,3)
sub(sum,1)

def sun_avg(range_val):
    for i in range(range_val):
        sum=sum+i
    avg=sum/range_val
    return sum,avg
s,avg=sun_avg(4)
print(s)
print(avg)
def get_name():
    name=input("Enter your name: ")
    return name.upper()

s=get_name()
print(s)



