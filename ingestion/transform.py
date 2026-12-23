# 금감원 데이터를 DB에 넣는 프로그램 중 DB에 맞는 모양으로 변환
from decimal import Decimal

def to_decimal(value):
    if value is None:
        return value
    else:
        return Decimal(str(value))

def to_int(value):
    if value is None:
        return value
    else:
        return int(value)

def clean_text(value):
    if value is None:
        return value
    else:
        result = "\n".join(line.rstrip() for line in value.split("\n"))
        return result
    
# 파일 안에서만 사용하는 함수는 앞에 _를 붙힌다.
def _to_common_base_row(data):
    result = {}
    result['dcls_month'] = data['dcls_month']
    result['fin_co_no'] = data['fin_co_no']
    result['fin_prdt_cd'] = data['fin_prdt_cd']
    result['fin_prdt_nm'] = data['fin_prdt_nm']
    result['join_way'] = data['join_way']
    result['mtrt_int'] = clean_text(data['mtrt_int'])
    result['spcl_cnd'] = clean_text(data['spcl_cnd'])
    result['join_deny'] = data['join_deny']
    result['join_member'] = data['join_member']
    result['etc_note'] = clean_text(data['etc_note'])
    result['max_limit'] = to_int(data['max_limit'])
    return result

def _to_common_option_row(data):
    result = {}
    result['dcls_month'] = data['dcls_month']
    result['fin_co_no'] = data['fin_co_no']
    result['fin_prdt_cd'] = data['fin_prdt_cd']
    result['save_trm'] = int(data['save_trm'])
    result['intr_rate_type'] = data['intr_rate_type']
    result['intr_rate'] = to_decimal(data['intr_rate'])
    result['intr_rate2'] = to_decimal(data['intr_rate2'])
    return result


def to_saving_base_row(data):
    return _to_common_base_row(data)

def to_deposit_base_row(data):
    return _to_common_base_row(data)


def to_saving_option_row(data):
    result = _to_common_option_row(data)
    result['rsrv_type'] = data['rsrv_type']
    return result
    
def to_deposit_option_row(data):
    return _to_common_option_row(data)


def to_financial_company_row(data):
    result = {}
    result['dcls_month'] = data['dcls_month']
    result['fin_co_no'] = data['fin_co_no']
    result['kor_co_nm'] = data['kor_co_nm']
    result['homp_url'] = data['homp_url']
    result['cal_tel'] = data['cal_tel']
    return result 