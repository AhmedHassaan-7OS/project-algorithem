def totalCost(mask, pos, cost): # Time: O(1) , space: O(1)
    n = len(cost) # Time: O(1) , space: O(1)
    # Base case: if all cities are visited, return the cost to return to the starting city (0)
    if mask == (1 << n) - 1: # Time: O(1) , space: O(1)
        return cost [pos][0] # Time: O(1) , space: O(1)
    ans = float('inf') # Time: O(1) , space: O(1)
    for i in range(n): # Loop over all cities >> Time: O(n) , space: O(1)
        if (mask & (1 << i)) == 0: # Time: O(1) , space: O(1)
            ans = min(ans, cost [pos][i] + totalCost(mask | (1 << i), i, cost)) 
            # Time:
                # Number of states = n * 2^n
                # For each state, loop over n cities
                # Total Time = O(n^2 * 2^n)
            # Space:
                # Recursion depth = O(n)
                # DP table (if memoization is used) = O(n * 2^n)
    return ans # Time: O(1) , space: O(1)

def tsp(cost): 
    mask = 1  
    pos = 0  
    return totalCost(mask, pos, cost)

if __name__ == "__main__" : 
    cost = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ] 
    result = tsp(cost)
    print(result)

# Overall Time Complexity: O(n^2 * 2^n)
# Overall Space Complexity: O(n * 2^n)
