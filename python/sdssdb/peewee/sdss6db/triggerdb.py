#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# @Author: Tom Dwelly (dwelly@mpe.mpg.de)
# @Date: Dec 2026
# @Filename: triggerdb.py
# @License: BSD 3-clause (http://www.opensource.org/licenses/BSD-3-Clause)

# derived from targetdb.py

# import datetime
# import os
# import numpy as np

from peewee import (
    AutoField,
    BigAutoField,
    # BigIntegerField,
    BooleanField,
    DateTimeField,
    # DeferredThroughModel,
    DoubleField,
    FloatField,
    ForeignKeyField,
    IntegerField,
    # ManyToManyField,
    TextField,
    # UUIDField,
    # fn,
)


from .. import BaseModel
from . import database
from .targetdb import (
    Instrument, Cadence, Carton,
    Observatory, Field, CartonToTarget
)


class TriggerdbBase(BaseModel):
    class Meta:
        # schema = "triggerdb"
        schema = "sandbox"   # change back after debug phase
        database = database
        use_reflection = False


class BroomRun(TriggerdbBase):
    pk = AutoField()
    repo = TextField(null=True)
    tag = TextField(null=True)
    plan = TextField(null=True)
    run_started = DateTimeField(null=True)
    status = IntegerField(null=True)
    added_on = DateTimeField(null=True)

    class Meta:
        table_name = "broom_run"


class SelectorRun(TriggerdbBase):
    pk = AutoField()
    selector = TextField(null=False)
    repo = TextField(null=True)
    tag = TextField(null=True)
    time_started = TextField(null=True)
    time_datafile = TextField(null=True)
    chpc_username = TextField(null=True)
    time_slug = TextField(null=True)
    metafile = TextField(null=True)
    metafile_timestamp = DateTimeField(null=True)
    datafile = TextField(null=True)
    datafile_timestamp = DateTimeField(null=True)
    mode = TextField(null=True)
    cmd = TextField(null=True)
    added_on = DateTimeField(null=True)
    active = BooleanField(null=False)
    # activated_on = DateTimeField(null=True)
    # deactivated_on = DateTimeField(null=True)

    class Meta:
        table_name = "selector_run"


class BroomRunToSelectorRun(TriggerdbBase):
    pk = BigAutoField()
    broom_run = ForeignKeyField(
        BroomRun,
        column_name="broom_run_pk",
        field="pk",
        backref="+",
    )
    selector_run = ForeignKeyField(
        SelectorRun,
        column_name="selector_run_pk",
        field="pk",
        backref="+",
    )
    fullname = TextField(null=True)
    description = TextField(null=True)
    object_class = TextField(null=True)
    owner = TextField(null=True)
    sasdir = TextField(null=True)
    meta_regex = TextField(null=True)
    active = BooleanField(null=False)
    ranking_mode = TextField(null=True)
    selector_weight = FloatField(null=True)
    class_weight = FloatField(null=True)

    added_on = DateTimeField(null=True)

    class Meta:
        table_name = "broom_run_to_selector_run"


class SelectorTarget(TriggerdbBase):
    pk = BigAutoField()
    selector_run = ForeignKeyField(
        SelectorRun,
        column_name="selector_run_pk",
        field="pk",
        backref="+",
    )
    sel_objid = TextField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    pmra = FloatField(null=True)
    pmdec = FloatField(null=True)
    epoch = FloatField(null=True)
    parallax = FloatField(null=True)
    search_radius = FloatField(null=True)
    merit = FloatField(null=True)
    n_exposures = IntegerField(null=True)
    dark_only = BooleanField(null=False)
    opt_brightness = TextField(null=True)
    ir_brightness = TextField(null=True)
    fiber_type = TextField(null=True)
    observe_from = FloatField(null=True)
    observe_until = FloatField(null=True)
    active = BooleanField(null=False)

    class Meta:
        table_name = "selector_target"


# class TriggerVetoLocation(TriggerdbBase):
#     pk = BigAutoField()
#     ra = DoubleField(null=True)
#     dec = DoubleField(null=True)
#     radius_deg = FloatField(null=True)
#     merit = FloatField(null=True)
#     n_exposures = IntegerField(null=True)
#     # mjd_start = FloatField(null=True)
#     # mjd_end = FloatField(null=True)
#     active = BooleanField(null=False)
#     valid_from = DateTimeField(null=True)
#     valid_until = DateTimeField(null=True)
#     added_on = DateTimeField(null=True)
#
#     class Meta:
#         table_name = "veto_location"


class TriggerTarget(TriggerdbBase):
    trigger_id = BigAutoField()
    # catalogid = BigIntegerField(null=True, index=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    pmra = FloatField(null=True)
    pmdec = FloatField(null=True)
    epoch = FloatField(null=True)
    parallax = FloatField(null=True)
    added_on = DateTimeField(null=True)

    class Meta:
        table_name = "trigger_target"


class TriggerMeta(TriggerdbBase):
    pk = BigAutoField()
    trigger_target = ForeignKeyField(
        TriggerTarget,
        column_name="trigger_id",
        field="trigger_id",
        null=True,
        index=True,
        backref="trigger_metas",
    )
    lambda_eff = FloatField(null=True)
    instrument = ForeignKeyField(
        Instrument,
        column_name="instrument_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_metas",
    )
    delta_ra = DoubleField(null=True)
    delta_dec = DoubleField(null=True)
    can_offset = BooleanField(null=False, default=False)
    inertial = BooleanField(null=True)
    score = FloatField(null=True)
    priority = IntegerField(null=True, index=True)
    value = FloatField(null=True)
    carton = ForeignKeyField(
        Carton,
        column_name="carton_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_metas",
        on_delete="CASCADE",
        on_update="CASCADE",
    )
    cadence = ForeignKeyField(
        Cadence,
        column_name="cadence_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_metas",
    )

    # columns from magnitude
    g = FloatField(null=True, index=True)
    r = FloatField(null=True, index=True)
    i = FloatField(null=True, index=True)
    z = FloatField(null=True)
    # j = FloatField(null=True)
    h = FloatField(null=True, index=True)
    # k = FloatField(null=True)
    gaia_g = FloatField(null=True, index=True)
    gaia_bp = FloatField(null=True)
    gaia_rp = FloatField(null=True)
    optical_prov = TextField(null=True)
    observe_from_mjd = FloatField(null=True)
    observe_until_mjd = FloatField(null=True)

    active = BooleanField(null=False)
    active_from = DateTimeField(null=True)
    active_until = DateTimeField(null=True)
    added_on = DateTimeField(null=True)

    class Meta:
        table_name = "trigger_meta"


# class TriggerMagnitude(TriggerdbBase):
#     pk = BigAutoField()
#     trigger_meta = ForeignKeyField(
#         TriggerMeta,
#         column_name="trigger_meta_pk",
#         field="pk",
#         null=True,
#         index=True,
#         backref="trigger_magnitudes",
#         on_delete="CASCADE",
#         on_update="CASCADE",
#     )
#     g = FloatField(null=True, index=True)
#     r = FloatField(null=True, index=True)
#     i = FloatField(null=True, index=True)
#     z = FloatField(null=True)
#     j = FloatField(null=True)
#     h = FloatField(null=True, index=True)
#     k = FloatField(null=True)
#     gaia_g = FloatField(null=True, index=True)
#     gaia_bp = FloatField(null=True)
#     gaia_rp = FloatField(null=True)
#     optical_prov = TextField(null=True)
#
#     class Meta:
#         table_name = "trigger_magnitude"


class TriggerMetaToSelectorTarget(TriggerdbBase):
    pk = BigAutoField()
    trigger_meta = ForeignKeyField(
        TriggerMeta,
        column_name="trigger_meta_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_meta_to_selector_targets",
    )
    selector_target = ForeignKeyField(
        SelectorTarget,
        column_name="selector_target_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_meta_to_selector_targets",
    )

    class Meta:
        table_name = "trigger_meta_to_selector_target"


class TriggerField(TriggerdbBase):
    pk = AutoField()
    trigger_field_id = IntegerField(null=True, index=True)
    racen = DoubleField(null=False)
    deccen = DoubleField(null=False)
    position_angle = FloatField(null=True)
    cadence = ForeignKeyField(
        Cadence,
        column_name="cadence_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_fields",
    )
    observatory = ForeignKeyField(
        Observatory,
        column_name="observatory_pk",
        field="pk",
        null=True,
        index=True,
        backref="fields",
    )
    observe_from_mjd = FloatField(null=True)
    observe_until_mjd = FloatField(null=True)
    merit = FloatField(null=True)
    active = BooleanField(null=False)
    added_on = DateTimeField(null=True)

    class Meta:
        table_name = "trigger_field"


class TriggerFieldToTargetField(TriggerdbBase):
    pk = AutoField()
    trigger_field = ForeignKeyField(
        TriggerField,
        column_name="trigger_field_pk",
        field="pk",
        null=True,
        index=True,
        backref="trigger_fields",
    )
    target_field = ForeignKeyField(
        Field,
        column_name="target_field_pk",
        field="pk",
        null=True,
        index=True,
        backref="target_fields",
    )
    added_on = DateTimeField(null=True)


class C2tToTriggerMeta(TriggerdbBase):
    pk = BigAutoField()
    carton_to_target = ForeignKeyField(
        CartonToTarget,
        column_name="carton_to_target_pk",
        field="pk",
        null=True,
        index=True,
        backref="c2t_to_trigger_metas",
    )
    trigger_meta = ForeignKeyField(
        TriggerMeta,
        column_name="trigger_meta_pk",
        field="pk",
        null=True,
        index=True,
        backref="c2t_to_trigger_metas",
    )

    class Meta:
        table_name = "c2t_to_trigger_meta"
