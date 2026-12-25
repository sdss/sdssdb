/*

APOGEE DRP EXPOSURE_STATUS information

*/

CREATE TABLE apogee_drp.exposure_status (
    PK SERIAL NOT NULL PRIMARY KEY,  --/D Primary key
    EXPOSURE_PK text,       --/D PK of the exposure's row in apogee_drp.exposure
    PLANFILE    text,       --/D Plan file the exposure was processed with
    APRED_VERS  text,       --/D Reduction version (e.g. daily, 1.3)
    V_APRED     text,       --/D apogee_drp software version (git) that did the processing
    INSTRUMENT  text,       --/D Instrument (apogee-n or apogee-s)
    TELESCOPE   text,       --/D Telescope (apo25m, lco25m, apo1m)
    PLATETYPE   text,       --/D Plan type (normal, cal, dark, sky, ...)
    MJD         integer,    --/D MJD of the night
    PLATE       integer,    --/D Plate ID (0 for FPS configurations)
    CONFIGID    text,       --/D FPS configuration ID
    DESIGNID    text,       --/D FPS design ID
    FIELDID     text,       --/D Field ID
    PROCTYPE    text,       --/D Processing step (AP3D, AP2D, APCFRAME)
    PBSKEY      text,       --/D Key of the batch (Slurm) run that did the processing
    CHECKTIME   timestamp,  --/D Time the outputs were checked
    NUM         integer,    --/D Exposure number
    SUCCESS     boolean,    --/D The step's output files exist and read
    QA_MASK     integer,    --/D QA bitmask from plan/check.py (0 = passed; AP3D rows only)
    QA_FLUX     real,       --/D The type's flux metric per read used for QA bit 4 (AP3D rows only)
    QA_OKAY     boolean,    --/D QA_MASK == 0 (AP3D rows only)
    CREATED timestamp with time zone DEFAULT now() NOT NULL  --/D Time the row was inserted
);
