
if __name__ == '__main__':
   q = []
   n = str(input().strip())
   for _ in range(int(n)):
      inp = str(input().strip())
      try:
         op,val = inp.split(' ')
      except ValueError:
         val = None
         op = inp.strip()
      # print(f"{op=} {val=}")
      match op:
         case '1':    
            q.append(val)
         case '2':   
            q.pop(0)
         case '3':   
            print(q[0])


            


            
         
