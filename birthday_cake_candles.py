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