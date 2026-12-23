## 금감원 api 요청 (클라이언트)
## 외부 api를 감싸는 모듈은 이렇게 부르는게 관례

import os
import requests
from dotenv import load_dotenv

load_dotenv()
FSS_API_KEY = os.getenv("FSS_API_KEY")
if not FSS_API_KEY:
    raise RuntimeError(f"FSS_API_KEY가 .env에 없습니다")

URL = "https://finlife.fss.or.kr/finlifeapi"
URL_KIND= {"company": "companySearch", # 금융회사
            "deposit": "depositProductsSearch", # 정기 예금
            "saving": "savingProductsSearch", # 적금
            "연금저축":"", # 통합연금포탈 사이트로 이관
            "주택담보대출":"mortgageLoanProductsSearch",
            "전세자금대출":"rentHouseLoanProductsSearch",
            "개인신용대출":"creditLoanProductsSearch",
            "개인사업자대출":"busiLoanProductsSearch"
            }
TOPFINGRPNO_KIND= {"은행":"020000",
                    "여신전문금융":"030200",
                    "저축은행":"030300",
                    "보험":"050000",
                    "금융투자":"060000",
                    }

def fss_fetch_one_json(url_kind, topfingrpno_kind, page_num):
    """
    한 페이지를 조회해 result로 돌려줍니다.
    url_kind: {금융회사 : company, 정기 예금 : deposit, 적금 : saving}
    topfingrpno: 회사 코드 {은행, 여신전문금융, 저축은행, 보험, 금융투자}
    """
    url = f"{URL}/{URL_KIND[url_kind]}.json" 
    params = {
        "auth": FSS_API_KEY,
        "topFinGrpNo": TOPFINGRPNO_KIND[topfingrpno_kind],
        "pageNo": page_num
    }
    response = requests.get(url=url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    result = data['result']
    if result["err_cd"] != "000":
        raise RuntimeError(f"API 오류 발생 (코드: {result['err_cd']}): {result["err_msg"]}")
    
    return result


def fetch_all_pages_json(url_kind, topfingrpno_kind):
    rows = {"baseList": [], "optionList": []}
    page_num = 1

    while True:
        result = fss_fetch_one_json(url_kind=url_kind, topfingrpno_kind=topfingrpno_kind, page_num=page_num)

        for list_name in rows:
            rows[list_name].extend(result.get(list_name, []))

        if page_num >= int(result['max_page_no']):
            break
        page_num += 1

    return rows
