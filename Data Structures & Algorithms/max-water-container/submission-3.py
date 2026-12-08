class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0,len(heights)-1
        area = 0
        while l<r:
            n_a = (r-l)*min(heights[l],heights[r])
            area = max(area,n_a)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
            n_a = (r-l)*min(heights[l],heights[r])
            

        return area


        