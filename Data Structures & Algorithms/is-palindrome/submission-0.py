class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = ""
        for c in s:
            if c.isalnum():
                s1+=c.lower()
        
        s1="".join(s1)

        s2=""
        for i in range(len(s1)-1,-1,-1):
            s2+=s1[i]

        palinCounter=0
        for i in range(0,len(s1)):
            if(s1[i]==s2[i]):
                palinCounter+=1
    
        if(palinCounter==len(s1)):
            return True

        return False
            