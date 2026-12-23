from ingestion.db import engine
from ingestion.fss_client import fetch_all_pages_json
from ingestion.transform import to_financial_company_row, to_deposit_base_row, to_saving_base_row,  to_deposit_option_row, to_saving_option_row
from ingestion.load import upsert_companies, upsert_deposit_products, upsert_deposit_options, upsert_saving_products, upsert_saving_options

COMPANY_TYPES = ["은행", "저축은행"] # 추후 추가: "여신전문금융", "보험", "금융투자"

def main():
    companies = []
    deposit_products, deposit_options = [], []
    saving_products, saving_options = [], []

    for company_type in COMPANY_TYPES:
        data = fetch_all_pages_json("company", company_type)
        companies.extend(to_financial_company_row(row) for row in data["baseList"])

        data = fetch_all_pages_json("deposit", company_type)
        deposit_products.extend(to_deposit_base_row(row) for row in data['baseList'])
        deposit_options.extend(to_deposit_option_row(row) for row in data['optionList'])

        data = fetch_all_pages_json("saving", company_type)
        saving_products.extend(to_saving_base_row(row) for row in data['baseList'])
        saving_options.extend(to_saving_option_row(row) for row in data['optionList'])

    for name, rows in [("예금", deposit_options), ("적금", saving_options)]:
        keys = {(r["dcls_month"], r["fin_co_no"], r["fin_prdt_cd"], r["save_trm"], r.get("rsrv_type"), r.get("intr_rate_type")) for r in rows}
        if len(keys) != len(rows):
            raise RuntimeError(f"{name} 옵션 키 중복: 수집 {len(rows)}건, 고유 키 {len(keys)}건")

    with engine.begin() as conn:
        upsert_companies(conn=conn, rows=companies)
        upsert_deposit_products(conn=conn, rows=deposit_products)
        upsert_deposit_options(conn=conn, rows=deposit_options)
        upsert_saving_products(conn=conn, rows=saving_products)
        upsert_saving_options(conn=conn, rows=saving_options)

    print(f"회사 {len(companies)}건, 예금 {len(deposit_products)}건, 적금 {len(saving_products)}건 저장")

if __name__ == "__main__":
    main()