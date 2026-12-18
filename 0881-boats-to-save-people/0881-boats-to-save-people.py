class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
       i=0
       j=len(people)-1
       c=0
       people.sort()
       while i<=j:
        if people[i]+people[j]<=limit:
            i+=1
        j-=1
        c+=1
       return c

