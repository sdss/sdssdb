/*

triggerdb schema for sdss6db.

Created Nov 2026 - Tom Dwelly

These tables support the dataflow for the SDSS-VI DUE TRIGGER project

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'triggerdb.'

*/



-- CREATE SCHEMA IF NOT EXISTS triggerdb;

-- SET search_path TO triggerdb;



CREATE TABLE sandbox.selector_run (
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
    added_on TIMESTAMP (0) WITH TIME ZONE,
    active BOOLEAN
    -- valid_from TIMESTAMP (0) WITH TIME ZONE,
    -- valid_until TIMESTAMP (0) WITH TIME ZONE
    );


CREATE TABLE sandbox.selector_target (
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


/*
TBD if the db is the best location for this information

CREATE TABLE sandbox.veto_location (
    pk SERIAL PRIMARY KEY NOT NULL,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    radius_deg REAL,
    -- mjd_start REAL,
    -- mjd_end REAL,
    active BOOLEAN,
    valid_from TIMESTAMP (0) WITH TIME ZONE,
    valid_until TIMESTAMP (0) WITH TIME ZONE,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );
*/


CREATE TABLE sandbox.broom_run (
    pk SERIAL PRIMARY KEY NOT NULL,
    repo TEXT,
    tag TEXT,
    plan TEXT,
    run_started TIMESTAMP (0) WITH TIME ZONE,
    status INTEGER,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );


CREATE TABLE sandbox.broom_run_to_selector_run (
    pk SERIAL PRIMARY KEY NOT NULL,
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
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );


/*

TRIGGER versions of target, carton_to_target, magnitude

These all live in triggerdb

-- trigger_target
This holds a unique list of all trigger targets that have
ever been considered (including any targets that already existed as
entries in targetdb.target) Rows are added as needed by the nightly
thebroom processing run. The added_on column records when the target
was first added to the database. Once added, these entries are never modified.


-- trigger_carton_to_target
This describes the time-evolving metadata
for each target. There can be multiple entries per trigger_id, but
only one of them is allowed to be "active" at any one time.  Changes
are journalled via the valid_from, valid_until columns. Changes to
target position (wrt the ra,dec in the corresponding trigger_target
table are recorded in the delta_ra,delta_dec columns.
The added_on column records when the entry was first added to the database.
New runs of thebroom may mark older entries in trigger_carton_to_target
with active=False.

-- trigger_magnitude
A new entry must be added to trigger_magnitude each time a new entry
is added to trigger_carton_to_target

*/


CREATE TABLE sandbox.trigger_target (
    trigger_id BIGSERIAL PRIMARY KEY,
    -- catalogid BIGINT,
    fiber_type TEXT,
    ra DOUBLE PRECISION,
    dec DOUBLE PRECISION,
    pmra REAL,
    pmdec REAL,
    epoch REAL,
    parallax REAL,
    -- active BOOLEAN,
    -- valid_from TIMESTAMP (0) WITH TIME ZONE,
    -- valid_until TIMESTAMP (0) WITH TIME ZONE,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE sandbox.trigger_carton_to_target (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    trigger_id BIGINT,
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
    observe_from_mjd REAL,
    observe_until_mjd REAL,
    active BOOLEAN,
    active_from TIMESTAMP (0) WITH TIME ZONE,
    active_until TIMESTAMP (0) WITH TIME ZONE,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE sandbox.trigger_magnitude (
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
    optical_prov TEXT
    );

CREATE TABLE sandbox.trigger_c2t_to_selector_target (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    trigger_carton_to_target_pk BIGINT,
    selector_target_pk BIGINT,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

CREATE TABLE sandbox.c2t_to_trigger_c2t (
    pk BIGSERIAL PRIMARY KEY NOT NULL,
    carton_to_target_pk BIGINT,
    trigger_carton_to_target_pk BIGINT,
    last_modified TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

/* managed by TheBroom */
CREATE TABLE sandbox.trigger_field (
    pk SERIAL PRIMARY KEY NOT NULL,
    trigger_field_id INTEGER,   -- can be duplicated by replacements
    racen DOUBLE PRECISION NOT NULL,
    deccen DOUBLE PRECISION NOT NULL,
    position_angle REAL,
    cadence_pk INTEGER,
    observatory_pk INTEGER,  -- or better in trigger_field_to_target_field?
    observe_from_mjd REAL,
    observe_until_mjd REAL,
    merit REAL,
    active BOOLEAN,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
    );

/* managed by ninja */
CREATE TABLE sandbox.trigger_field_to_target_field (
    pk SERIAL PRIMARY KEY NOT NULL,
    trigger_field_pk INTEGER,
    target_field_pk INTEGER,
    added_on TIMESTAMP (0) WITH TIME ZONE default current_timestamp
);


-- Foreign keys

ALTER TABLE ONLY sandbox.broom_run_to_selector_run
    ADD CONSTRAINT broom_run_fk
    FOREIGN KEY (broom_run_pk) REFERENCES sandbox.broom_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.broom_run_to_selector_run
    ADD CONSTRAINT broom_run_to_selector_run_selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES sandbox.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.selector_target
    ADD CONSTRAINT selector_target_selector_run_fk
    FOREIGN KEY (selector_run_pk) REFERENCES sandbox.selector_run(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;


ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT trigger_carton_to_target_trigger_id_fk
    FOREIGN KEY (trigger_id) REFERENCES sandbox.trigger_target(trigger_id)
    ON UPDATE CASCADE ON DELETE CASCADE;

/* Defer the below until doing the real thing
ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT trigger_carton_to_target_carton_fk
    FOREIGN KEY (carton_pk) REFERENCES targetdb.carton(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT trigger_carton_to_target_instrument_fk
    FOREIGN KEY (instrument_pk) REFERENCES targetdb.instrument(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.trigger_carton_to_target
    ADD CONSTRAINT trigger_carton_to_target_cadence_fk
    FOREIGN KEY (cadence_pk) REFERENCES targetdb.cadence(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

Defer the above until doing the real thing */

ALTER TABLE ONLY sandbox.trigger_magnitude
    ADD CONSTRAINT trigger_carton_to_target_fk
    FOREIGN KEY (trigger_carton_to_target_pk) REFERENCES sandbox.trigger_carton_to_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.trigger_c2t_to_selector_target
    ADD CONSTRAINT trigger_c2t_to_selector_target_tc2t_fk
    FOREIGN KEY (trigger_carton_to_target_pk) REFERENCES sandbox.trigger_carton_to_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

ALTER TABLE ONLY sandbox.trigger_c2t_to_selector_target
    ADD CONSTRAINT trigger_c2t_to_selector_target_selector_target_fk
    FOREIGN KEY (selector_target_pk) REFERENCES sandbox.selector_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;

/* Defer the below until doing the real thing

ALTER TABLE ONLY sandbox.c2t_to_trigger_c2t
    ADD CONSTRAINT c2t_to_trigger_c2t_carton_to_target_fk
    FOREIGN KEY (carton_to_target_pk) REFERENCES targetdb.carton_to_target_pk
    ON UPDATE CASCADE ON DELETE CASCADE;
*/

ALTER TABLE ONLY sandbox.c2t_to_trigger_c2t
    ADD CONSTRAINT c2t_to_trigger_c2t_trigger_carton_to_target_fk
    FOREIGN KEY (trigger_carton_to_target_pk) REFERENCES sandbox.trigger_carton_to_target(pk)
    ON UPDATE CASCADE ON DELETE CASCADE;



/*
TODO add foriegn keys and indices for trigger field tables
*/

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

CREATE INDEX CONCURRENTLY trigger_selector_run_time_slug_idx
    ON sandbox.selector_run
    USING BTREE(time_slug);

CREATE INDEX CONCURRENTLY trigger_selector_run_metafile_idx
    ON sandbox.selector_run
    USING BTREE(metafile);


CREATE INDEX ON sandbox.trigger_target (catalogid);
CREATE INDEX ON sandbox.trigger_target (fiber_type);
CREATE INDEX ON sandbox.trigger_target (q3c_ang2ipix(ra, dec));
CREATE INDEX ON sandbox.trigger_target (added_on);


CREATE INDEX ON sandbox.trigger_carton_to_target (instrument_pk);
CREATE INDEX ON sandbox.trigger_carton_to_target (priority);
CREATE INDEX ON sandbox.trigger_carton_to_target (observe_from_mjd);
CREATE INDEX ON sandbox.trigger_carton_to_target (observe_until_mjd);
CREATE INDEX ON sandbox.trigger_carton_to_target (active);
CREATE INDEX ON sandbox.trigger_carton_to_target (valid_from);
CREATE INDEX ON sandbox.trigger_carton_to_target (valid_until);
CREATE INDEX ON sandbox.trigger_carton_to_target (added_on);

CREATE INDEX ON sandbox.trigger_magnitude (g);
CREATE INDEX ON sandbox.trigger_magnitude (r);
CREATE INDEX ON sandbox.trigger_magnitude (i);
CREATE INDEX ON sandbox.trigger_magnitude (gaia_g);
CREATE INDEX ON sandbox.trigger_magnitude (h);







/*
catalogdb table used by TRIGGER to link entries in
trigger_target to catalogdb.catalog

DEBUG version initially puts all of these tables in the sandbox.
TODO replace 'sandbox.' -> 'catalogdb'

TOD move this section into catalogdb/catalogdb.sql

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
