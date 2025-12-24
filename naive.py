def totalCost(vis, pos, cnt, cost): # Time: O(1) , space: O(1)
    n = len(cost) # Time: O(1) , space: O(1)
    # Base case: if all cities are visited, return the cost to return to the starting city (0)
    if cnt == n: # Time: O(1) , space: O(1)
        return cost[pos][0] # Time: O(1) , space: O(1)
    ans = float('inf') # Time: O(1) , space: O(1)
    for i in range(1, n): # Loop over all cities >> Time: O(n) , space: O(1)
        if not vis[i]: # Time: O(1) , space: O(1)
            vis[i] = True
            ans = min(ans, cost[pos][i] + totalCost(vis, i, cnt + 1, cost)) 
            # Time:
                # Recursion tree has (n-1)! leaves
                # Each leaf represents a complete permutation
                # Total recursive calls ≈ n! / e (using Stirling's approximation)
                # Each call does O(n) work in loop
                # Total Time = O(n! * n)
            # Space:
                # Recursion depth = O(n)
                # Visited array = O(n)
                # Total Space = O(n)
            vis[i] = False
    return ans # Time: O(1) , space: O(1)

def tsp(cost): 
    n = len(cost) # Time: O(1) , space: O(1)
    vis = [False] * n # Time: O(n) , space: O(n)
    vis[0] = True # Time: O(1) , space: O(1)
    cnt = 1 # Time: O(1) , space: O(1)
    return totalCost(vis, 0, cnt, cost)
    # Time: O(n! * n)
    # Space: O(n)

if __name__ == "__main__" : 
    cost = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ] 
    result = tsp(cost) # Time: O(n! * n) , Space: O(n)
    print(result) # Time: O(1) , space: O(1)

# Overall Time Complexity: O(n! * n)
# Overall Space Complexity: O(n)