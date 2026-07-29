nums=[2,3,1,1,4]
def canJump(nums):
        gas = 0
        for n in nums:
            if gas < 0:
                return False
            elif n > gas:
                gas = n
            gas -= 1
            
        return True
print(canJump(nums))