## Author: Vinoth D
## Title : Calculating the Average of given numbers 
## Mail: vinothdhanavel2503@gmail.com 


def Average(*args):
    '''given a series of numbers returns their average. eg:Average(1,3,4,5)  '''
    if len(args)==0:
        print("wrong input, please give me some number")
    else:
        Avg=sum(args)/len(args)
        print("Average")
        print(Avg)
        return Avg

        
        

        
