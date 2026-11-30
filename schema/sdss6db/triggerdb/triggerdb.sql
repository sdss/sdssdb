/*

trigger schema for sdss6db.

Created Nov 2026 - Tom Dwelly

These tables support the dataflow for the SDSS-VI DUE TRIGGER project

DEBUG version puts all of these tables in the sandbox

*/



-- CREATE SCHEMA IF NOT EXISTS trigger;

-- SET search_path TO trigger;


CREATE TABLE sandbox.broom_run (
    pk INTEGER PRIMARY KEY NOT NULL,
    repo TEXT,
    tag TEXT,
    plan TEXT,
    run_started TIMESTAMP,
    status INTEGER,
    added_on TIMESTAMP);


CREATE TABLE sandbox.broom_run_to_selector_run (
    pk INTEGER PRIMARY KEY NOT NULL,
    broom_run_pk INTEGER,
    selector_run_pk INTEGER,
    fullname TEXT,
    description TEXT,
    object_class TEXT,
    owner TEXT,
    sasdir TEXT,
    meta_regexp TEXT,
    active BOOLEAN,
    /*
    ranking_param0 TEXT,
    ranking_param1 REAL,
    ranking_param2 REAL,
    */
    added_on TIMESTAMP);


CREATE TABLE sandbox.selector_run (
    pk INTEGER PRIMARY KEY NOT NULL,
    selector TEXT NOT NULL,
    repo TEXT,
    tag TEXT,
    time_started TIMESTAMP,
    time_datafile TIMESTAMP,
    chpc_username TEXT,
    datafilename TEXT,
    mode TEXT,
    cmd TEXT,
    added_on TIMESTAMP,
    active BOOLEAN,
    activated_on TIMESTAMP,
    deactivated_on TIMESTAMP );


CREATE TABLE sandbox.selector_target (
    pk BIGINT PRIMARY KEY NOT NULL,
    selector_run_pk INTEGER NOT NULL,
    sel_objid TEXT,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    pmra REAL,
    pmdec REAL,
    epoch REAL,
    parallax REAL,
    search_radius REAL,
    merit REAL,
    n_exposures INTEGER,
    dark_only BOOLEAN,
    opt_brightness TEXT,
    ir_brightness TEXT,
    fiber_type TEXT,
    observe_from REAL,
    observe_until REAL );



CREATE TABLE sandbox.veto_location (
    pk INTEGER PRIMARY KEY NOT NULL,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    radius_deg REAL,
    mjd_start REAL,
    mjd_end REAL,
    date_added TIMESTAMP,
    active BOOLEAN);


-- Foreign keys

ALTER TABLE ONLY sandbox.broom_run_to_selector_run
    ADD CONSTRAINT broom_run_fk
    FOREIGN KEY (broom_run_pk) REFERENCES sandbox.broom_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.broom_run_to_selector_run
    ADD CONSTRAINT selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES sandbox.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.selector_target
    ADD CONSTRAINT selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES sandbox.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;





-- Indices

CREATE INDEX CONCURRENTLY trigger_selector_target_q3c_ang2ipix_idx
    ON sandbox.selector_target
    USING BTREE(q3c_ang2ipix(ra, dec));


CREATE INDEX CONCURRENTLY trigger_veto_location_q3c_ang2ipix_idx
    ON sandbox.veto_location
    USING BTREE(q3c_ang2ipix(ra, dec));

CREATE INDEX CONCURRENTLY trigger_broom_run_status_idx
    ON sandbox.broom_run
    USING BTREE(status);

CREATE INDEX CONCURRENTLY trigger_broom_run_plan_idx
    ON sandbox.broom_run
    USING BTREE(plan);

CREATE INDEX CONCURRENTLY trigger_broom_run_to_selector_run_active_idx
    ON sandbox.broom_run_to_selector_run
    USING BTREE(active);

CREATE INDEX CONCURRENTLY trigger_selector_run_selector_idx
    ON sandbox.selector_run
    USING BTREE(selector);
