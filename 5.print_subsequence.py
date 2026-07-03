arr = [3,1,2]
n = len(arr)
def subsequrnce(i,arr,current):
    
    
        if(i==len(arr)):
            print(current)
            return 
        # take 
        current.append(arr[i]) 
        subsequrnce(i+1,arr,current)
        # Don't take
        current.pop()
        subsequrnce(i+1,arr,current)

subsequrnce(0,arr,[])

#  
#         []    i=0     (3)
#                   /          \
#               Take          Don't Take
#              [3]               []
#             /   \             /    \
#          Take   Don't      Take    Don't
#         [3,1]   [3]        [1]      []
#         /  \    /  \       /  \     /  \
#  [3,1,2][3,1] [3,2] [3] [1,2] [1] [2]   []