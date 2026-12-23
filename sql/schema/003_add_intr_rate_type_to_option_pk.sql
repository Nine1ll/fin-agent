BEGIN;

ALTER TABLE deposit_option DROP CONSTRAINT deposit_option_pkey;
ALTER TABLE deposit_option ADD PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd, save_trm, intr_rate_type);

ALTER TABLE saving_option DROP CONSTRAINT saving_option_pkey;
ALTER TABLE saving_option ADD PRIMARY KEY (dcls_month, fin_co_no, fin_prdt_cd, save_trm, rsrv_type, intr_rate_type);

COMMIT;