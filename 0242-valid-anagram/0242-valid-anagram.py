class Solution(object):
    def isAnagram(self, s, t):
        str1={}
        str2={}
        if len(s)==len(t):
            for i in s:
                if i in str1:
                    str1[i]+=1
                else:
                    str1[i]=1
            for i in t:
                if i in str2:
                    str2[i]+=1
                else:
                    str2[i]=1
            return str1==str2
        return False
            