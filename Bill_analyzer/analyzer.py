from collections import defaultdict

#Gen
def large_expenses(bills, threshold=100):
    for b in bills:
        if b.amount > threshold:
            yield b

#Analysis
def total_spent(bills):
    return sum(b.amount for b in bills)

def category_summary(bills):
    summary = defaultdict(float)
    for b in bills:
        summary[b.category] += b.amount
    return dict(summary)

#Comprehension
def filter_by_category(bills, category):
    return [b for b in bills if b.category == category]

#anomaly detection
def detect_anomalies(bills):
    if not bills:
        return []
    
    category_map = defaultdict(list)
    for b in bills:
        category_map[b.category].append(b.amount)
        
    anomalies = []
    
    for b in bills:
        avg = sum(category_map[b.category]) / len(category_map[b.category])
        if b.amount > avg * 1.5:
            anomalies.append(b)

    return anomalies

def unique_categories(bills):
    return {b.category for b in bills}

def sort_by_amount(bills):
    return sorted(bills, key=lambda b: b.amount)

def top_categories(bills):
    if not bills:
        return "No data"
    
    summary = category_summary(bills)
    return max(summary, key=summary.get)


def monthly_trend(bills):
    trend = defaultdict(lambda: defaultdict(float))
    for b in bills:
        month = b.date[:7] # show only year-month
        trend[month][b.category] += b.amount
        
    return trend

def print_monthly_trend(bills):
    trend = monthly_trend(bills)
    
    for category, month in trend.items():
        print(f"\nCategory: {category}")
        for month,total in month.items():
            print(f"  {month}: {total}")