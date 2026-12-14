CREATE TABLE financial_company (
    dcls_month CHAR(6) NOT NULL,
    fin_co_no VARCHAR(20) NOT NULL,
    kor_co_nm VARCHAR(50) NOT NULL,
    homp_url VARCHAR(200),
    cal_tel VARCHAR(200),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (dcls_month, fin_co_no)
);

CREATE TABLE deposit_product (
    dcls_month CHAR(6) NOT NULL,
    fin_co_no VARCHAR(20) NOT NULL,
    fin_prdt_cd VARCHAR(50) NOT NULL,
    fin_prdt_nm VARCHAR(200) NOT NULL,
    join_way TEXT,
    mtrt_int TEXT,
    spcl_cnd TEXT, 
    join_deny CHAR(1),
    join_member TEXT,
    etc_note TEXT,
    max_limit BIGINT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd),
    FOREIGN KEY (dcls_month, fin_co_no)
        REFERENCES financial_company (dcls_month, fin_co_no)
);


CREATE TABLE deposit_option (
    dcls_month CHAR(6) NOT NULL,
    fin_co_no VARCHAR(20) NOT NULL,
    fin_prdt_cd VARCHAR(50) NOT NULL,
    save_trm INTEGER NOT NULL,
    intr_rate_type CHAR(1),
    intr_rate NUMERIC(5,2),
    intr_rate2 NUMERIC(5,2),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd, save_trm),
    FOREIGN KEY (dcls_month, fin_co_no, fin_prdt_cd)
        REFERENCES deposit_product (dcls_month, fin_co_no, fin_prdt_cd)
);

CREATE TABLE saving_product (
    dcls_month CHAR(6) NOT NULL,
    fin_co_no VARCHAR(20) NOT NULL,
    fin_prdt_cd VARCHAR(50) NOT NULL,
    fin_prdt_nm VARCHAR(200) NOT NULL,
    join_way TEXT,
    mtrt_int TEXT,
    spcl_cnd TEXT, 
    join_deny CHAR(1),
    join_member TEXT,
    etc_note TEXT,
    max_limit BIGINT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd),
    FOREIGN KEY (dcls_month, fin_co_no)
        REFERENCES financial_company (dcls_month, fin_co_no)
);

CREATE TABLE saving_option (
    dcls_month CHAR(6) NOT NULL,
    fin_co_no VARCHAR(20) NOT NULL,
    fin_prdt_cd VARCHAR(50) NOT NULL,
    save_trm INTEGER NOT NULL,
    rsrv_type CHAR(1) NOT NULL, 
    intr_rate_type CHAR(1),
    intr_rate NUMERIC(5,2),
    intr_rate2 NUMERIC(5,2),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd, save_trm, rsrv_type),
    FOREIGN KEY (dcls_month, fin_co_no, fin_prdt_cd)
        REFERENCES saving_product (dcls_month, fin_co_no, fin_prdt_cd)
);