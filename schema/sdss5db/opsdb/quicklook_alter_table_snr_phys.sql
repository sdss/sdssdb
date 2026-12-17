/*

Add the physical S/N-vs-H fit columns (apogee_mountain snrhmag_model) and the
H-magnitude range of the configuration to the quicklook and quickred tables.

All columns are nullable; existing rows get NULL.  Adding a nullable column
with no default only updates the catalog, so it is fast on large tables.
Safe to re-run (IF NOT EXISTS).

Run as the table owner (sdss), once per site, giving the schema name:

    psql -h sdss5-db -U sdss -d sdss5db -v schema=opsdb_apo -f quicklook_alter_table_snr_phys.sql
    psql -h sdss5-db -U sdss -d sdss5db -v schema=opsdb_lco -f quicklook_alter_table_snr_phys.sql

Do this BEFORE installing an sdssdb version whose Quicklook/Quickred models
have these fields: peewee selects every model field, so readers would fail
on a database that does not have the columns yet.

Rollback:
    ALTER TABLE :"schema".quicklook DROP COLUMN snr_standard_phys, DROP COLUMN snr_predict_phys,
        DROP COLUMN logsnr_hmag_coef_phys, DROP COLUMN snrhmag_logs0, DROP COLUMN snrhmag_ht,
        DROP COLUMN snrhmag_status, DROP COLUMN hmag_min, DROP COLUMN hmag_max;
    ALTER TABLE :"schema".quickred DROP COLUMN snr_standard_phys,
        DROP COLUMN logsnr_hmag_coef_phys, DROP COLUMN snrhmag_logs0, DROP COLUMN snrhmag_ht,
        DROP COLUMN snrhmag_status, DROP COLUMN hmag_min, DROP COLUMN hmag_max;

*/

\set ON_ERROR_STOP on

BEGIN;

ALTER TABLE :"schema".quicklook
    ADD COLUMN IF NOT EXISTS snr_standard_phys REAL,
    ADD COLUMN IF NOT EXISTS snr_predict_phys REAL,
    ADD COLUMN IF NOT EXISTS logsnr_hmag_coef_phys REAL[],
    ADD COLUMN IF NOT EXISTS snrhmag_logs0 REAL,
    ADD COLUMN IF NOT EXISTS snrhmag_ht REAL,
    ADD COLUMN IF NOT EXISTS snrhmag_status TEXT,
    ADD COLUMN IF NOT EXISTS hmag_min REAL,
    ADD COLUMN IF NOT EXISTS hmag_max REAL;

ALTER TABLE :"schema".quickred
    ADD COLUMN IF NOT EXISTS snr_standard_phys REAL,
    ADD COLUMN IF NOT EXISTS logsnr_hmag_coef_phys REAL[],
    ADD COLUMN IF NOT EXISTS snrhmag_logs0 REAL,
    ADD COLUMN IF NOT EXISTS snrhmag_ht REAL,
    ADD COLUMN IF NOT EXISTS snrhmag_status TEXT,
    ADD COLUMN IF NOT EXISTS hmag_min REAL,
    ADD COLUMN IF NOT EXISTS hmag_max REAL;

COMMIT;
