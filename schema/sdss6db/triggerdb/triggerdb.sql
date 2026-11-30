/*

triggerdb schema for sdss6db.

Created Nov 2026 - Tom Dwelly

These tables support the dataflow for the SDSS-VI DUE TRIGGER project

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'triggerdb.'

*/



-- CREATE SCHEMA IF NOT EXISTS triggerdb;

-- SET search_path TO triggerdb;


CREATE TABLE sandbox.broom_run (
    pk INTEGER PRIMARY KEY NOT NULL,
    repo TEXT,
    tag TEXT,
    plan TEXT,
    run_started TIMESTAMP (0) WITH TIME ZONE,
    status INTEGER,
    added_on TIMESTAMP (0) WITH TIME ZONE);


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
    -- details TBD
    ranking_param0 TEXT,
    ranking_param1 REAL,
    ranking_param2 REAL,
    */
    added_on TIMESTAMP (0) WITH TIME ZONE);


CREATE TABLE sandbox.selector_run (
    pk INTEGER PRIMARY KEY NOT NULL,
    selector TEXT NOT NULL,
    repo TEXT,
    tag TEXT,
    time_started TIMESTAMP (0) WITH TIME ZONE,
    time_datafile TIMESTAMP (0) WITH TIME ZONE,
    chpc_username TEXT,
    datafilename TEXT,
    mode TEXT,
    cmd TEXT,
    added_on TIMESTAMP (0) WITH TIME ZONE,
    active BOOLEAN,
    activated_on TIMESTAMP (0) WITH TIME ZONE,
    deactivated_on TIMESTAMP (0) WITH TIME ZONE );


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
    observe_from_mjd REAL,
    observe_until_mjd REAL );



CREATE TABLE sandbox.veto_location (
    pk INTEGER PRIMARY KEY NOT NULL,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    radius_deg REAL,
    mjd_start REAL,
    mjd_end REAL,
    date_added TIMESTAMP (0) WITH TIME ZONE,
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















/*
Set of targetdb tables used by TRIGGER
Modelled on the SDSS-V catalogdb.too_target and catalogdb.too_metadata tables

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'triggerdb.'

TOD move this section into targetdb/targetdb.sql 

*/
CREATE TABLE sandbox.trigger_target (
    trigger_id BIGINT PRIMARY KEY,
    -- catalogid BIGINT,
    fiber_type TEXT,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    pmra REAL,
    pmdec REAL,
    epoch REAL,
    parallax REAL,
    added_date TIMESTAMP (0) WITH TIME ZONE
);

CREATE INDEX ON sandbox.trigger_target (added_date);
-- CREATE INDEX ON sandbox.trigger_target (catalogid);
CREATE INDEX ON sandbox.trigger_target (q3c_ang2ipix(ra, dec));

CREATE TABLE sandbox.trigger_metadata (
    trigger_id BIGINT PRIMARY KEY REFERENCES sandbox.trigger_target(trigger_id),
    sky_brightness_mode TEXT,
    lambda_eff REAL,
    u_mag REAL,
    g_mag REAL,
    r_mag REAL,
    i_mag REAL,
    z_mag REAL,
    optical_prov TEXT,
    gaia_bp_mag REAL,
    gaia_rp_mag REAL,
    gaia_g_mag REAL,
    h_mag REAL,
    delta_ra REAL,
    delta_dec REAL,
    can_offset BOOLEAN,
    inertial BOOLEAN,
    n_exposures SMALLINT,
    priority SMALLINT,
    active BOOLEAN,
    observe_from_mjd REAL,
    observe_until_mjd REAL,
    last_modified_date TIMESTAMP (0) WITH TIME ZONE
);


/*
catalogdb table used by TRIGGER to link to catalogdb.catalog

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'catalogdb'

TOD move this section into catalogdb/trigger/trigger.sql 

*/

CREATE TABLE sandbox.catalog_to_trigger_target (
    catalogid BIGINT,
    target_id BIGINT,
    version_id SMALLINT,
    distance REAL,
    best BOOLEAN,
    added_date TIMESTAMP (0) WITH TIME ZONE
);

CREATE INDEX catalog_to_trigger_target_catalogid_idx ON sandbox.catalog_to_trigger_target(catalogid);
CREATE INDEX catalog_to_trigger_target_target_id_idx ON sandbox.catalog_to_trigger_target(target_id);
CREATE INDEX catalog_to_trigger_target_best_idx ON sandbox.catalog_to_trigger_target(best);
CREATE INDEX catalog_to_trigger_target_version_id_idx ON sandbox.catalog_to_trigger_target(version_id);




/* 
CREATE TABLE sandbox.trigger_target (
    -- pk BIGINT PRIMARY KEY NOT NULL,
    catalogid BIGINT PRIMARY KEY NOT NULL,
    healpix_29 BIGINT,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    pmra REAL,
    pmdec REAL,
    epoch REAL,
    parallax REAL,
    added_on TIMESTAMP);

CREATE TABLE sandbox.trigger_carton_to_target (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    catalogid BIGINT,
    lambda_eff REAL,
    instrument_pk INTEGER,
    delta_ra DOUBLE PRECISION,
    delta_dec DOUBLE PRECISION,
    can_offset BOOLEAN NOT NULL DEFAULT false,
    inertial BOOLEAN,
    priority INTEGER,
    value REAL,
    carton_pk INTEGER,
    cadence_pk INTEGER,
    added_on TIMESTAMP,
    observe_from REAL,
    observe_until REAL);


CREATE TABLE sandbox.trigger_metadata (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    trigger_carton_to_target_pk BIGINT,
    g REAL,
    r REAL,
    i REAL,
    z REAL,
    j REAL,
    h REAL,
    k REAL,
    gaia_g REAL,
    gaia_bp REAL,
    gaia_rp REAL,
    optical_prov TEXT);

-- TRIGGER Foreign keys

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT trigger_carton_to_target_instrument_fk
    FOREIGN KEY (instrument_pk) REFERENCES targetdb.instrument(pk);

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT carton_fk
    FOREIGN KEY (carton_pk) REFERENCES targetdb.carton(pk)
    ON UPDATE CASCADE ON DELETE CASCADE
    DEFERRABLE INITIALLY DEFERRED;

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT catalogid_fk
    FOREIGN KEY (catalogid) REFERENCES sandbox.trigger_target(catalogid)
    DEFERRABLE INITIALLY DEFERRED;

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT cadence_fk
    FOREIGN KEY (cadence_pk) REFERENCES targetdb.cadence(pk);

ALTER TABLE ONLY sandbox.trigger_magnitude
    ADD CONSTRAINT trigger_carton_to_target_fk
    FOREIGN KEY (trigger_carton_to_target_pk) REFERENCES sandbox.trigger_carton_to_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE
    DEFERRABLE INITIALLY DEFERRED;


-- TRIGGER Indices
CREATE INDEX CONCURRENTLY trigger_target_healpix_29_idx
    ON sandbox.trigger_target
    USING BTREE(healpix_29);

CREATE INDEX CONCURRENTLY trigger_target_q3c_ang2ipix_idx
    ON sandbox.trigger_target
    USING BTREE(q3c_ang2ipix(ra, dec));

CREATE INDEX CONCURRENTLY trigger_magnitude_trigger_carton_to_target_pk_idx
    ON sandbox.trigger_magnitude
    USING BTREE(trigger_carton_to_target_pk);

CREATE INDEX CONCURRENTLY trigger_carton_pk_idx
    ON sandbox.trigger_carton_to_target
    USING BTREE(carton_pk);
CREATE INDEX CONCURRENTLY trigger_catalogid_idx
    ON sandbox.trigger_carton_to_target
    USING BTREE(catalogid);
CREATE INDEX CONCURRENTLY trigger_cadence_pk_idx
    ON sandbox.trigger_carton_to_target
    USING BTREE(cadence_pk);
CREATE INDEX CONCURRENTLY trigger_c2t_instrument_pk_idx
    ON sandbox.trigger_carton_to_target
    USING BTREE(instrument_pk);
CREATE INDEX CONCURRENTLY trigger_carton_to_target_priority_idx
    ON sandbox.trigger_carton_to_target
    USING BTREE(priority);



*/
