/*

triggerdb schema for sdss6db.

Created Dec 2026 - Tom Dwelly

These tables support the dataflow for the SDSS-VI DUE TRIGGER project

*/

CREATE SCHEMA IF NOT EXISTS triggerdb;

/* this breaks q3c indexing */
-- SET search_path TO triggerdb;

/* Tidying up
-- DROP TABLE IF EXISTS sandbox.selector_run CASCADE;
-- DROP TABLE IF EXISTS sandbox.selector_target CASCADE;
-- DROP TABLE IF EXISTS sandbox.broom_run CASCADE;
-- DROP TABLE IF EXISTS sandbox.broom_run_to_selector_run CASCADE;
-- DROP TABLE IF EXISTS sandbox.trigger_target CASCADE;
-- DROP TABLE IF EXISTS sandbox.trigger_meta CASCADE;
-- DROP TABLE IF EXISTS sandbox.trigger_meta_to_selector_target CASCADE;
-- DROP TABLE IF EXISTS sandbox.c2t_to_trigger_meta CASCADE;
-- DROP TABLE IF EXISTS sandbox.trigger_field CASCADE;
-- DROP TABLE IF EXISTS sandbox.trigger_field_to_target_field CASCADE;
*/

CREATE TABLE triggerdb.selector_run (
    pk SERIAL PRIMARY KEY NOT NULL,
    selector TEXT NOT NULL,
    repo TEXT,
    tag TEXT,
    time_started TEXT,
    time_datafile TEXT,
    chpc_username TEXT,
    time_slug TEXT,
    metafile TEXT,
    metafile_timestamp TIMESTAMP (0) WITH TIME ZONE,
    datafile TEXT,
    datafile_timestamp TIMESTAMP (0) WITH TIME ZONE,
    mode TEXT,
    cmd TEXT,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp,
    active BOOLEAN
    );


CREATE TABLE triggerdb.selector_target (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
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
    observe_until REAL,
    active BOOLEAN
    );


CREATE TABLE triggerdb.broom_run (
    pk SERIAL PRIMARY KEY NOT NULL,
    repo TEXT,
    tag TEXT,
    plan TEXT,
    run_started TIMESTAMP (0) WITH TIME ZONE,
    status INTEGER,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );


CREATE TABLE triggerdb.broom_run_to_selector_run (
    pk SERIAL PRIMARY KEY NOT NULL,
    broom_run_pk INTEGER,
    selector_run_pk INTEGER,
    fullname TEXT,
    description TEXT,
    object_class TEXT,
    owner TEXT,
    sasdir TEXT,
    meta_regex TEXT,
    active BOOLEAN,
    selector_weight REAL,
    class_weight REAL,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );


/*

TRIGGER versions of target, carton_to_target

These all live in triggerdb

-- trigger_target   -> trigger version of targetdb.target
This holds a unique list of all trigger targets that have ever been
considered (including any targets that already existed as entries in
targetdb.target) Rows are added as needed by the nightly thebroom
processing run. The added_on column records when the target was first
added to the database. Once added, these entries are never modified.


-- trigger_meta    -> trigger version of targetdb.carton_to_target
This describes the time-evolving metadata for each target. There can
be multiple entries per trigger_id, but only one of them is allowed to
be "active" at any one time.  Changes are journalled via the
valid_from, valid_until columns. Changes to target position (wrt the
ra,dec in the corresponding trigger_target table are recorded in the
delta_ra,delta_dec columns.  The added_on column records when the
entry was first added to the database.  New runs of thebroom may mark
older entries in trigger_carton_to_target with active=False. Also
contains magnitude information.

*/


CREATE TABLE triggerdb.trigger_target (
    trigger_id BIGSERIAL PRIMARY KEY,
    -- catalogid BIGINT,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    pmra REAL,
    pmdec REAL,
    epoch REAL,
    parallax REAL,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE triggerdb.trigger_meta (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    trigger_id BIGINT NOT NULL,
    lambda_eff REAL,
    instrument_pk INTEGER,
    delta_ra DOUBLE PRECISION,
    delta_dec DOUBLE PRECISION,
    can_offset BOOLEAN NOT NULL DEFAULT false,
    inertial BOOLEAN,
    score REAL,
    priority INTEGER,
    value REAL,
    carton_pk INTEGER,
    cadence_pk INTEGER,
    g REAL,
    r REAL,
    i REAL,
    z REAL,
    h REAL,
    gaia_g REAL,
    gaia_bp REAL,
    gaia_rp REAL,
    optical_prov TEXT,
    observe_from_mjd REAL,
    observe_until_mjd REAL,
    active BOOLEAN,
    active_from TIMESTAMP (0) WITH TIME ZONE default current_timestamp,
    active_until TIMESTAMP (0) WITH TIME ZONE,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE triggerdb.trigger_meta_to_selector_target (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    trigger_meta_pk BIGINT,
    selector_target_pk BIGINT,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE triggerdb.c2t_to_trigger_meta (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    carton_to_target_pk BIGINT,
    trigger_meta_pk BIGINT,
    last_modified TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

/* managed by TheBroom */
CREATE TABLE triggerdb.trigger_field (
    pk SERIAL PRIMARY KEY NOT NULL,
    trigger_field_id INTEGER NOT NULL UNIQUE,
    broom_run_pk INTEGER,
    racen DOUBLE PRECISION NOT NULL,
    deccen DOUBLE PRECISION NOT NULL,
    position_angle REAL NOT NULL,
    cadence_pk INTEGER,
    observatory_pk INTEGER,
    observe_from_mjd REAL,
    observe_until_mjd REAL,
    merit REAL,
    active BOOLEAN,
    active_from TIMESTAMP (0) WITH TIME ZONE default current_timestamp,
    active_until TIMESTAMP (0) WITH TIME ZONE,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

/* managed by ninja */
CREATE TABLE triggerdb.trigger_field_to_target_field (
    pk SERIAL PRIMARY KEY NOT NULL,
    trigger_field_pk INTEGER,
    target_field_pk INTEGER,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
);



-- Foreign keys

ALTER TABLE ONLY triggerdb.broom_run_to_selector_run
    ADD CONSTRAINT broom_run_fk
    FOREIGN KEY (broom_run_pk) REFERENCES triggerdb.broom_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.broom_run_to_selector_run
    ADD CONSTRAINT broom_run_to_selector_run_selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES triggerdb.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY triggerdb.selector_target
    ADD CONSTRAINT selector_target_selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES triggerdb.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY triggerdb.trigger_meta
    ADD CONSTRAINT trigger_meta_trigger_id_fk
    FOREIGN KEY (trigger_id) REFERENCES triggerdb.trigger_target(trigger_id)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_meta
    ADD CONSTRAINT trigger_meta_carton_fk
    FOREIGN KEY (carton_pk) REFERENCES targetdb.carton(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_meta
    ADD CONSTRAINT trigger_meta_instrument_fk
    FOREIGN KEY (instrument_pk) REFERENCES targetdb.instrument(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_meta
    ADD CONSTRAINT trigger_meta_cadence_fk
    FOREIGN KEY (cadence_pk) REFERENCES targetdb.cadence(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY triggerdb.trigger_meta_to_selector_target
    ADD CONSTRAINT trigger_meta_to_selector_target_trigger_meta_fk
    FOREIGN KEY (trigger_meta_pk) REFERENCES triggerdb.trigger_meta(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_meta_to_selector_target
    ADD CONSTRAINT trigger_meta_to_selector_target_selector_target_fk
    FOREIGN KEY (selector_target_pk) REFERENCES triggerdb.selector_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY triggerdb.c2t_to_trigger_meta
    ADD CONSTRAINT c2t_to_trigger_meta_carton_to_target_fk
    FOREIGN KEY (carton_to_target_pk) REFERENCES targetdb.carton_to_target
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.c2t_to_trigger_meta
    ADD CONSTRAINT c2t_to_trigger_meta_trigger_meta_fk
    FOREIGN KEY (trigger_meta_pk) REFERENCES triggerdb.trigger_meta(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY triggerdb.trigger_field
    ADD CONSTRAINT trigger_field_broom_run_fk
    FOREIGN KEY (broom_run_pk) REFERENCES triggerdb.broom_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_field
    ADD CONSTRAINT trigger_field_cadence_fk
    FOREIGN KEY (cadence_pk) REFERENCES targetdb.cadence(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY triggerdb.trigger_field
    ADD CONSTRAINT trigger_field_observatory_fk
    FOREIGN KEY (observatory_pk) REFERENCES targetdb.observatory(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

-- Indices

CREATE INDEX ON triggerdb.selector_target USING BTREE(q3c_ang2ipix(ra, dec));

CREATE INDEX ON triggerdb.broom_run USING BTREE(status);
CREATE INDEX ON triggerdb.broom_run USING BTREE(plan);

CREATE INDEX ON triggerdb.broom_run_to_selector_run USING BTREE(active);

CREATE INDEX ON triggerdb.selector_run USING BTREE(selector);
CREATE INDEX ON triggerdb.selector_run USING BTREE(time_slug);
CREATE INDEX ON triggerdb.selector_run  USING BTREE(metafile);

CREATE INDEX ON triggerdb.trigger_target (q3c_ang2ipix(ra, dec));
CREATE INDEX ON triggerdb.trigger_target (added_on);

CREATE INDEX ON triggerdb.trigger_meta (instrument_pk);
CREATE INDEX ON triggerdb.trigger_meta (priority);
CREATE INDEX ON triggerdb.trigger_meta (g);
CREATE INDEX ON triggerdb.trigger_meta (r);
CREATE INDEX ON triggerdb.trigger_meta (i);
CREATE INDEX ON triggerdb.trigger_meta (gaia_g);
CREATE INDEX ON triggerdb.trigger_meta (h);
CREATE INDEX ON triggerdb.trigger_meta (observe_from_mjd);
CREATE INDEX ON triggerdb.trigger_meta (observe_until_mjd);
CREATE INDEX ON triggerdb.trigger_meta (active);
CREATE INDEX ON triggerdb.trigger_meta (active_from);
CREATE INDEX ON triggerdb.trigger_meta (active_until);
CREATE INDEX ON triggerdb.trigger_meta (added_on);

CREATE INDEX ON triggerdb.trigger_field (q3c_ang2ipix(racen, deccen));
CREATE INDEX ON triggerdb.trigger_field (trigger_field_id);
CREATE INDEX ON triggerdb.trigger_field (observe_from_mjd);
CREATE INDEX ON triggerdb.trigger_field (observe_until_mjd);
CREATE INDEX ON triggerdb.trigger_field (merit);
CREATE INDEX ON triggerdb.trigger_field (active);

/*
catalogdb table used by TRIGGER to link entries in
trigger_target to catalogdb.catalog

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'catalogdb'

TODO move this section into catalogdb/catalogdb.sql

Maybe let xmatch-rs manage this?

*/

/* testing inside sandbox still -> move to catalogdb soon

CREATE TABLE sandbox.catalog_to_trigger_target (
 catalogid      BIGINT,
 trigger_id     INTEGER,
 healpix_29     BIGINT,
 distance       DOUBLE PRECISION,
 best           BOOLEAN,
 added_by_phase SMALLINT,
 added_on       TIMESTAMP (0) WITH TIME ZONE,
 version_id     INTEGER,
 pk             BIGINT not null
);

CREATE INDEX ON sandbox.catalog_to_trigger_target(catalogid);
CREATE INDEX ON sandbox.catalog_to_trigger_target(trigger_id);
CREATE INDEX ON sandbox.catalog_to_trigger_target(version_id);

*/

-- Permissions

-- sdss: full access to the schema and its objects.
GRANT ALL PRIVILEGES ON SCHEMA triggerdb TO sdss;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA triggerdb TO sdss;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA triggerdb TO sdss;
GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA triggerdb TO sdss;

-- sdss_user: read-only access.
GRANT USAGE ON SCHEMA triggerdb TO sdss_user;
GRANT SELECT ON ALL TABLES IN SCHEMA triggerdb TO sdss_user;
GRANT SELECT ON ALL SEQUENCES IN SCHEMA triggerdb TO sdss_user;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA triggerdb TO sdss_user;

-- Apply the same privileges to objects created in the future.
ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT ALL PRIVILEGES ON TABLES TO sdss;
ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT ALL PRIVILEGES ON SEQUENCES TO sdss;
ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT ALL PRIVILEGES ON FUNCTIONS TO sdss;

ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT SELECT ON TABLES TO sdss_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT SELECT ON SEQUENCES TO sdss_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA triggerdb GRANT EXECUTE ON FUNCTIONS TO sdss_user;
