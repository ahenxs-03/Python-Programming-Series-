# Example 1. use Useme to return a list of all student
def example (file):
    f=open(file,"r")
    f.readline() # droping header line 
                 # read in your test case to know your pattern
    current=f.readline()# careful ! one line one control is gone
    collect=[]
    while current!="":# empty the next to last line
       element=current.split(',')# split by to retrieve list
       # now element is list [name, humanities... header]
       collect.append(element[0])# here I asked for name , so 0 
    return(collect)
# test
fileo="Useme.csv"
print(example(fileo))
print("complete")