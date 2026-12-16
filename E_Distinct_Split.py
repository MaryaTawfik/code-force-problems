for _ in range(int(input())):
    n = int(input())
    s = input()
    
    # Step 1: Track the total count of each character for the right side
    right_freq = {}
    for char in s:
        right_freq[char] = right_freq.get(char, 0) + 1
        
    left_seen = set()
    max_distinct = 0

    for i in range(n - 1):
        char = s[i]
        left_seen.add(char)
        
        # Remove the current character from the right side's pool
        right_freq[char] -= 1
        if right_freq[char] == 0:
            del right_freq[char]
            
        # Calculate f(a) + f(b) at the current split
        current_total = len(left_seen) + len(right_freq)
        
        if current_total > max_distinct:
            max_distinct = current_total
            
    print(max_distinct)