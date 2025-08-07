

def fibonacci(n):
    if n == 0 : return 0
    elif n==1 : return 1
    else: 
        return fibonacci( n-1 ) + fibonacci ( n-2)
    

if __name__ == "__main__":
    print(fibonacci(3)) # 2
    print(fibonacci(4)) # 3
    print(fibonacci(5)) # 5
    print(fibonacci(6)) # 8
    print(fibonacci(7)) # 13
    print(fibonacci(8)) # 21
    print(fibonacci(9)) # 34
    print(fibonacci(10)) # 55
    
