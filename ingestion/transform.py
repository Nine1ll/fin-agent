from decimal import Decimal

def to_decimal(value):
    if value is None:
        return value
    else:
        return Decimal(str(value))

def to_saving_option_row(data):
    result = {}
    result['dcls_month'] = data['dcls_month']
    result['fin_co_no'] = data['fin_co_no']
    result['fin_prdt_cd'] = data['fin_prdt_cd']
    result['save_trm'] = int(data['save_trm'])
    result['rsrv_type'] = data['rsrv_type']
    result['intr_rate_type'] = data['intr_rate_type']
    result['intr_rate'] = to_decimal(data['intr_rate'])
    result['intr_rate2'] = to_decimal(data['intr_rate2'])
    return result
    
