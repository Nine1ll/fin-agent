# TODO 테스트 케이스
# - DB에 없는 필드는 결과에서 뺀다
from decimal import Decimal
import pytest
from ingestion.transform import to_saving_option_row


SAMPLE_SAVING_OPTION = {
    "dcls_month": "202611",
    "fin_co_no": "0010001",
    "fin_prdt_cd": "WR0001F",
    "intr_rate_type": "S",
    "intr_rate_type_nm": "단리",
    "rsrv_type": "S",
    "rsrv_type_nm": "정액적립식",
    "save_trm": "12",
    "intr_rate": 2.7,
    "intr_rate2": 3.1,
}

def test_save_trm_문자열을_정수로_바꾼다():
    raw = {**SAMPLE_SAVING_OPTION}
    row = to_saving_option_row(raw)
    assert row['save_trm'] == 12

@pytest.mark.parametrize("입력, 기대값", [
    (2.7, Decimal('2.7')),
    (0, Decimal("0")),
    (None, None)
]) 
def test_intr_rate_변환(입력, 기대값):
    raw = {**SAMPLE_SAVING_OPTION, "intr_rate": 입력}
    assert to_saving_option_row(raw)["intr_rate"] == 기대값


def test_DB에_없는_필드는_결과에서_뺀다():
    row = to_saving_option_row({**SAMPLE_SAVING_OPTION})
    assert set(row.keys()) == {
        'dcls_month',
        'fin_co_no',
        'fin_prdt_cd',
        'save_trm',
        'rsrv_type',
        'intr_rate_type',
        'intr_rate',
        'intr_rate2'
    }