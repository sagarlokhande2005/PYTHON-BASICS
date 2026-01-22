x = 14
y = 13
if x > y:             # if is followed by condition which is followed by :    # That's standard syntax
  print('yes, x is indeed greater than y') 
  print('I want to be part of if clause as well, so i have given 4 indents before print()') 
print('this statement is not part of if clause, hence there is no indent here')


if 4 > 5:
    print('four is greater than five')
else:
    print('four is smaller than five')
    
height = 176
if height < 140:
    print('too short')
elif height < 180:
    print('height is ok')
else:
    print('too tall')
    
    

is_subscribed = False
if is_subscribed:              # Read it like - if True do THIS else do THAT
    print('Thank you for the subscription!')  
else:
    print('Please subscribe')
    

x = 3
y = 4
 
if x < y and x + y > 5:
    print('both statements are true')
 
if x < y or x > y:
    print('one of the statement is true')
 
if x < y and not x + y < 5:
    print('both the statements must be true')
    

x = 7
if x > 10:
    print('x is greater than 10')
    if x > 20:
        print('x is greater than 20')
        if x > 30:
            print('x is greater than 30')
        else:
            print('x is smaller than 30')
    else:
        print('x is smaller than 20')
else:
    print('x is smaller than 10')