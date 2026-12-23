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

UPSERT_DEPOSIT_PRODUCT = text("""
    INSERT INTO deposit_product (dcls_month, fin_co_no, fin_prdt_cd, fin_prdt_nm, join_way, mtrt_int, spcl_cnd, join_deny, join_member, etc_note, max_limit)
    VALUES (:dcls_month, :fin_co_no, :fin_prdt_cd, :fin_prdt_nm, :join_way, :mtrt_int, :spcl_cnd, :join_deny, :join_member, :etc_note, :max_limit)
    ON CONFLICT (dcls_month, fin_co_no, fin_prdt_cd)
    DO UPDATE SET
        fin_prdt_nm = EXCLUDED.fin_prdt_nm,
        join_way = EXCLUDED.join_way,
        mtrt_int = EXCLUDED.mtrt_int,
        spcl_cnd = EXCLUDED.spcl_cnd,
        join_deny = EXCLUDED.join_deny,
        join_member = EXCLUDED.join_member,
        etc_note = EXCLUDED.etc_note,
        max_limit = EXCLUDED.max_limit,
        updated_at = NOW()
""")

UPSERT_DEPOSIT_OPTION = text("""
    INSERT INTO deposit_option (dcls_month, fin_co_no, fin_prdt_cd, save_trm, intr_rate_type, intr_rate, intr_rate2)
    VALUES (:dcls_month, :fin_co_no, :fin_prdt_cd, :save_trm, :intr_rate_type, :intr_rate, :intr_rate2)
    ON CONFLICT (dcls_month, fin_co_no, fin_prdt_cd, save_trm, intr_rate_type)
    DO UPDATE SET
        intr_rate = EXCLUDED.intr_rate,
        intr_rate2 = EXCLUDED.intr_rate2,
        updated_at = NOW()
""")

UPSERT_SAVING_PRODUCT = text("""
    INSERT INTO saving_product (dcls_month, fin_co_no, fin_prdt_cd, fin_prdt_nm, join_way, mtrt_int, spcl_cnd, join_deny, join_member, etc_note, max_limit)
    VALUES (:dcls_month, :fin_co_no, :fin_prdt_cd, :fin_prdt_nm, :join_way, :mtrt_int, :spcl_cnd, :join_deny, :join_member, :etc_note, :max_limit)
    ON CONFLICT (dcls_month, fin_co_no, fin_prdt_cd)
    DO UPDATE SET
        fin_prdt_nm = EXCLUDED.fin_prdt_nm,
        join_way = EXCLUDED.join_way,
        mtrt_int = EXCLUDED.mtrt_int,
        spcl_cnd = EXCLUDED.spcl_cnd,
        join_deny = EXCLUDED.join_deny,
        join_member = EXCLUDED.join_member,
        etc_note = EXCLUDED.etc_note,
        max_limit = EXCLUDED.max_limit,
        updated_at = NOW()
""")

UPSERT_SAVING_OPTION = text("""
    INSERT INTO saving_option (dcls_month, fin_co_no, fin_prdt_cd, save_trm, rsrv_type, intr_rate_type, intr_rate, intr_rate2)
    VALUES (:dcls_month, :fin_co_no, :fin_prdt_cd, :save_trm, :rsrv_type, :intr_rate_type, :intr_rate, :intr_rate2)
    ON CONFLICT (dcls_month, fin_co_no, fin_prdt_cd, save_trm, rsrv_type, intr_rate_type)
    DO UPDATE SET
        intr_rate = EXCLUDED.intr_rate,
        intr_rate2 = EXCLUDED.intr_rate2,
        updated_at = NOW()
""")


def upsert_companies(conn, rows):
    conn.execute(UPSERT_COMPANY, rows)

def upsert_deposit_products(conn, rows):
    conn.execute(UPSERT_DEPOSIT_PRODUCT, rows)

def upsert_saving_products(conn, rows):
    conn.execute(UPSERT_SAVING_PRODUCT, rows)

def upsert_deposit_options(conn, rows):
    conn.execute(UPSERT_DEPOSIT_OPTION, rows)

def upsert_saving_options(conn, rows):
    conn.execute(UPSERT_SAVING_OPTION, rows)
