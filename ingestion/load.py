from sqlalchemy import text

UPSERT_COMPANY = text("""
    INSERT INTO financial_company (dcls_month, fin_co_no, kor_co_nm, homp_url, cal_tel)
    VALUES (:dcls_month, :fin_co_no, :kor_co_nm, :homp_url, :cal_tel)
    ON CONFLICT (dcls_month, fin_co_no)
    DO UPDATE SET
        kor_co_nm = EXCLUDED.kor_co_nm,
        homp_url = EXCLUDED.homp_url,
        cal_tel = EXCLUDED.cal_tel,
        updated_at = NOW()
""")

def upsert_companies(conn, rows):
    conn.execute(UPSERT_COMPANY, rows)



if __name__ == "__main__":
    from ingestion.db import engine
    from ingestion.fss_client import fetch_all_pages_json
    from ingestion.transform import to_financial_company_row

    data = fetch_all_pages_json("company", "은행")                       # 가져오기
    rows = [to_financial_company_row(row) for row in data["baseList"]]   # 변환

    with engine.begin() as conn:                                         # 저장
        upsert_companies(conn, rows)
    print(f"{len(rows)}건 저장")