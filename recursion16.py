#all combination of balanced parentheses for 
def parentheses(open,close,output):
    if open==0 and close==0:
        print(output)
        return
    if open>0:
        parentheses(open-1,close,output+"(")
    if close>open:
        parentheses(open,close-1,output+")")
n=int(input("enter number of pair of parentheses:"))  
parentheses(n,n,"")          