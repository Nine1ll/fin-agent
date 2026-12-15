from decimal import Decimal

def to_decimal(value):
    if value is None:
        return value
    else:
        return Decimal(str(value))

def to_saving_option_row(data):
    result = {}
    result['save_trm'] = int(data['save_trm'])
    result['intr_rate'] = to_decimal(data['intr_rate'])
    return result
    
