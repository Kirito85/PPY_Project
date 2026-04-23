from exceptions import InvalidBillFormat
from utils import validate_date

class Bill:
    def __init__(self,date,category,amount, description):
        validate_date(date)
        
        self.date = date
        self.category = category
        
        try:
            self.amount = float(amount)
        except ValueError:
            raise InvalidBillFormat(f"Invalid amount: {amount}")
        self.description = description
        
    def __repr__(self):
        return f"Bill(date={self.date}, category={self.category}, amount={self.amount}, description={self.description})"
    