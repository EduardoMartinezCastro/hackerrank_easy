"""
    From an array of integers ARR of size N, get the largest integer of size S
    and print its number of occurrences inside of it

    1 <= N <= 10e5
    1 <= ARR[i] <= 10e7

    SOLUTION

    Time complexity: O(n)
    Extra space: O(n)

    Used a dict to store the count of number occurences; and an auxiliary variable
    to keep track of largest element.

 
"""


def birthdayCakeCandles(candles):
    # Write your code here
    candles_count = dict()
    max_size = -1
    
    for candle in candles:
        if candles_count.get(candle) is None:
            candles_count[candle] = 1
        else:
            candles_count[candle] += 1
        
        if candle > max_size:
            max_size = candle
    
    return candles_count[max_size]


if __name__ == "__main__":
    test_case = [18, 90 , 90, 13, 90, 75, 90, 8, 90, 43]
    output = birthdayCakeCandles(test_case)

    print(output)