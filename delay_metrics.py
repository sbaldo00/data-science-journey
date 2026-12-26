def classify_delay(minutes):
    if minutes < 0:
        raise ValueError("Delay cannot be negative")
    elif minutes == 0:
        return "On time"
    elif minutes <= 15:
        return "Minor delay"
    else:
        return "Major delay"



def calculate_delay_rate(delays, threshold=15):
    if not delays:
        raise ValueError("Delay list cannot be empty")
    delay_n = 0
    for delay in delays:
        if delay > threshold:
            delay_n += 1
    return (delay_n / len(delays)) * 100


def main():
    print(classify_delay(10))
    print(f"{calculate_delay_rate([0, 5, 10, 20, 30]):.1f}%")
    
                
if __name__ == "__main__":
    main()        

delay_n = 0