for _ in range(int(input())):
    n=int(input())
    print(f"? 1 {n}", flush=True)
    total_ones = int(input())
    if total_ones == 0 or total_ones ==n:
        print("!NO",flush=True)
        continue
    print(f"? 1 {total_ones}",flush = True)
    ones_in = int(input())
    if ones_in < total_ones:
        print("!YES",flush= True)
    else:
        print("!NO",flush = True)