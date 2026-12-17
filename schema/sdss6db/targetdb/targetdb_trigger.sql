/*
A few manual entries in targetdb to support the DUE-TRIGGER program
Run this once and once only
*/

-- Add a placeholder entry to targetdb.version

INSERT INTO targetdb.version (pk, plan, tag, target_selection,robostrategy)
VALUES (301, '', '', True, False);

-- Add two default cartons for TRIGGER targets, using the pk of the version
-- entry we just added (i.e. 301)

INSERT INTO targetdb.carton (explorer_pk, category_pk, version_pk, carton, program)
VALUES (0, 0, 301, 'trigger_boss', 'trigger');

INSERT INTO targetdb.carton (explorer_pk, category_pk, version_pk, carton, program)
VALUES (0, 0, 301, 'trigger_apogee', 'trigger');
