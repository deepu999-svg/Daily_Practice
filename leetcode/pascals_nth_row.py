class Solution:
    def getRow(self, numRows: int) -> list[int]:
        l=[[1],[1,1]]
        if numRows==0:
            return [1]
        elif numRows ==1:
            return l[1]
            

        c=1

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
        return l[-1]
        


        