def classify_pm25(value):
    try:
        if 0<=value:
            if value <=50:
                return "Good" 
            elif value<=100:
                return "Moderate"
            elif value<=200:
                return "Poor"
            elif value<=300:
                return "Very Poor"
            elif value>300:
                return "Severe"
        else:
            return None
    except Exception:
       return None
l=[None,-10,"hello"]
for i in l:
    print(classify_pm25(i))