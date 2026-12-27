class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        l=[[1],[1,1]]
        if numRows==0:
            return []
        elif numRows ==1:
            return [[1]]
        elif numRows ==2:
            return l

        c=2

        def rer(last_list,c):
            if c==numRows:
                return
            k=[]
            k.append(1)

            for i in range(0,len(last_list)-1):
                k.append(last_list[i]+last_list[i+1])
            k.append(1)
            l.append(k)
            c+=1
            rer(k,c)
        rer(l[1],c)
        return l
        


        