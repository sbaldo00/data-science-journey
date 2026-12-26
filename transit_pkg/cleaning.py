def clean_temperatures(raw_values):
    clean_list = []
    for raw_value in raw_values:
        cleaned = raw_value.strip()
        if cleaned == "" or cleaned.upper() == "N/A":
            continue
        try:
            temp = float(cleaned)
        except ValueError:
            raise ValueError(f"Invalid reading: {cleaned}")
        else:
            clean_list.append(temp)
    return clean_list
