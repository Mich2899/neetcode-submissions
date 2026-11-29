#]]
class Solution:
    def isValid(self, s: str) -> bool:

        if(len(s)==1):
            return False

        myStack = []

        for i in range(0, len(s)):
            if(s[i]=='[' or s[i]=='{' or s[i]=="("):
                myStack.append(s[i])
            else:
                if(myStack):
                    myChar = myStack.pop()
                    if s[i]=='}' and myChar!='{':
                        return False
                    elif s[i]==']' and myChar!='[':
                        return False
                    elif s[i]==')' and myChar!='(':
                        return False
                else:
                    return False

        if(myStack):
            return False

        return True
               
