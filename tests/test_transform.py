from decimal import Decimal
import pytest
from ingestion.transform import to_saving_option_row, to_deposit_option_row, to_saving_base_row, to_deposit_base_row, to_financial_company_row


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
SAMPLE_DEPOSIT_OPTION = {
    "dcls_month": "202611",
    "fin_co_no": "0010001",
    "fin_prdt_cd": "WR0001F",
    "save_trm": "12",
    "intr_rate_type": "S",
    "intr_rate_type_nm": "단리",
    "intr_rate": 2.7,
    "intr_rate2": 3.1,
}
SAMPLE_SAVING_BASE = {
    'dcls_month': '202612', 
    'fin_co_no': '0010345', 
    'fin_prdt_cd': 'HK00102', 
    'kor_co_nm': '애큐온저축은행', 
    'fin_prdt_nm': '애(愛)랑해적금', 
    'join_way': '스마트폰', 
    'mtrt_int': '만기후 1개월 이내 해지시 : 약정금리(가입시 기본금리 및 만기시점 달성 우대금리) \n만기후 1개월 초과 이후 해지 시 : 보통예금이율(연0.1%)', 
    'spcl_cnd': '최대 연5.0% 우대금리 적용 \n※ 우대금리 적용조건\n① 아이사랑우대(임신,출산,자녀)_1회만 인정 : 연3.5%\n② 입출금통장 월 평잔(50만원) 3회이상 : 연1.5%', 
    'join_deny': '1', 'join_member': '만 19세 이상 개인', 'etc_note': '불입금액 :\n1만원 이상 ~ 30만원 이하 \n1인 1계좌', 
    'max_limit': 300000, 
    'dcls_strt_day': '20261221', 
    'dcls_end_day': None, 
    'fin_co_subm_day': '202612211300'
    }
SAMPLE_DEPOSIT_BASE = {
    'dcls_month': '202612',
    'fin_co_no': '0010002', 
    'fin_prdt_cd': '00320342', 
    'kor_co_nm': '한국스탠다드차타드은행', 
    'fin_prdt_nm': 'e-그린세이브예금', 
    'join_way': '인터넷,스마트폰', 
    'mtrt_int': '만기 후 1개월: 약정이율의 50%\n만기 후 1개월 초과 1년 이내: 약정이율의 30%\n만기 후 1년 초과: 약정이율의 10%',
    'spcl_cnd': '1.SC제일은행 최초 거래 신규고객에 대하여 우대 이율을 제공함 (보너스이율0.2%)                     \n2.만기일에 아래의 조건을 모두 충족하는 경우에 보너스이율을 제공함\n-6~12개월제(만기일시지급식) 5천만원 이상 가입\n-만기일 기준 전전월 마지막 영업일에 수익증권(펀드)*을 3천만원 이상 보유 시\n(가입기간: 6개월~1년제/ 보너스이율:0.1% / 만기해약하는 경우에 한해 보너스이율을 적용함)', 
    'join_deny': '1', 
    'join_member': '개인(개인사업자 포함)', 
    'etc_note': '디지털채널 전용상품 (인터넷, 모바일뱅킹)', 
    'max_limit': 1000000000, 
    'dcls_strt_day': '20261221', 
    'dcls_end_day': '99991231', 
    'fin_co_subm_day': '202612211526'
    }
SAMPLE_FINANCIAL_COMPANY = {
    'dcls_month': '202612', 
    'fin_co_no': '0010001', 
    'kor_co_nm': '우리은행', 
    'dcls_chrg_man': '개인상품마케팅부, 1588-5000\n부동산금융부,  1588-5000', 
    'homp_url': 'https://spot.wooribank.com/pot/Dream?withyou=po', 
    'cal_tel': '15885000'
}

@pytest.mark.parametrize(
        "sample, converter",
        [
            (SAMPLE_SAVING_BASE, to_saving_base_row),
            (SAMPLE_DEPOSIT_BASE, to_deposit_base_row),
        ],
        ids=['saving', 'deposit']
)
@pytest.mark.parametrize(
    "입력, 기대값",[
        (1000000000, 1000000000),
        ("1000000000", 1000000000),
        (None, None)
    ]
)
def test_max_limit_변환(입력, 기대값, sample, converter):
    raw = {**sample, "max_limit": 입력}
    assert converter(raw)['max_limit'] == 기대값

@pytest.mark.parametrize(
        "sample, converter",
        [
            (SAMPLE_SAVING_BASE, to_saving_base_row),
            (SAMPLE_DEPOSIT_BASE, to_deposit_base_row),
        ],
        ids=['saving', 'deposit']
)
@pytest.mark.parametrize(
    "입력, 기대값", 
    [
        ("우대 0.2%)     \n2.만기일", "우대 0.2%)\n2.만기일"),   # 줄 끝 공백 제거, 줄바꿈 유지
        ("첫 줄\n둘째 줄", "첫 줄\n둘째 줄"),                    # 정상 문장은 그대로
        (None, None),                                      # 값이 없으면 None
    ],
    ids=['end_strip','normal','None']
)
def test_긴_문장의_줄끝_공백을_정리한다(입력, 기대값, sample, converter):
    raw = {**sample, "mtrt_int": 입력, "spcl_cnd": 입력, "etc_note": 입력}
    row = converter(raw)
    assert row["mtrt_int"] == 기대값
    assert row["spcl_cnd"] == 기대값
    assert row["etc_note"] == 기대값 # 줄 끝 공백이 있는 행 saving 25개, deposit 32개 확인

@pytest.mark.parametrize(
        "sample, converter",
        [
            (SAMPLE_SAVING_OPTION, to_saving_option_row),
            (SAMPLE_DEPOSIT_OPTION, to_deposit_option_row),
        ],
        ids=['saving', 'deposit']
)
def test_trm_문자열을_정수로_바꾼다(sample, converter):
    raw = {**sample}
    row = converter(raw)
    assert row['save_trm'] == 12

@pytest.mark.parametrize(
        "sample, converter",
        [
            (SAMPLE_SAVING_OPTION, to_saving_option_row),
            (SAMPLE_DEPOSIT_OPTION, to_deposit_option_row),
        ],
        ids=['saving', 'deposit']
)
@pytest.mark.parametrize("입력, 기대값", [
    (2.7, Decimal('2.7')),
    (0, Decimal("0")),
    (None, None)
]) 
def test_intr_rate_변환(입력, 기대값, sample, converter):
    raw = {**sample, "intr_rate": 입력}
    assert converter(raw)["intr_rate"] == 기대값

@pytest.mark.parametrize(
        "sample, converter, keys",
        [
            (SAMPLE_SAVING_OPTION, to_saving_option_row, {'dcls_month','fin_co_no','fin_prdt_cd','save_trm','rsrv_type','intr_rate_type','intr_rate','intr_rate2'}),
            (SAMPLE_DEPOSIT_OPTION, to_deposit_option_row, {'dcls_month','fin_co_no','fin_prdt_cd','save_trm','intr_rate_type','intr_rate','intr_rate2'}),
            (SAMPLE_SAVING_BASE, to_saving_base_row, {'dcls_month','fin_co_no','fin_prdt_cd','fin_prdt_nm','join_way','mtrt_int','spcl_cnd','join_deny','join_member','etc_note','max_limit'}),
            (SAMPLE_DEPOSIT_BASE, to_deposit_base_row, {'dcls_month','fin_co_no','fin_prdt_cd','fin_prdt_nm','join_way','mtrt_int','spcl_cnd','join_deny','join_member','etc_note','max_limit'}),
            (SAMPLE_FINANCIAL_COMPANY, to_financial_company_row, {'dcls_month','fin_co_no','kor_co_nm','homp_url','cal_tel'})
        ],
        ids=['saving_option', 'deposit_option', 'saving_base', 'deposit_base', 'financial_company']
)
def test_DB에_없는_필드는_결과에서_뺀다(sample, converter, keys):
    row = converter({**sample})
    assert set(row.keys()) == keys