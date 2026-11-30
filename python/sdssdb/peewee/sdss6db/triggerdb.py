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
    DateField,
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


class TriggerdbBase(BaseModel):
    class Meta:
        schema = "triggerdb"
        database = database
        use_reflection = False


class BroomRun(TriggerdbBase):
    pk = AutoField()
    repo = TextField(null=True)
    tag = TextField(null=True)
    plan = TextField(null=True)
    run_started = DateField(null=True)
    status = IntegerField(null=True)
    added_on = DateField(null=True)

    class Meta:
        table_name = "broom_run"


class SelectorRun(TriggerdbBase):
    pk = AutoField()
    selector = TextField(null=False)
    repo = TextField(null=True)
    tag = TextField(null=True)
    time_started = DateField(null=True)
    time_datafile = DateField(null=True)
    chpc_username = TextField(null=True)
    datafilename = TextField(null=True)
    mode = TextField(null=True)
    cmd = TextField(null=True)
    added_on = DateField(null=True)
    active = BooleanField(null=False)
    activated_on = DateField(null=True)
    deactivated_on = DateField(null=True)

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
    meta_regexp = TextField(null=True)
    active = BooleanField(null=False)
    # add ranking params
    added_on = DateField(null=True)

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
    observe_from_mjd = FloatField(null=True)
    observe_until_mjd = FloatField(null=True)

    class Meta:
        table_name = "selector_target"


class TriggerVetoLocation(TriggerdbBase):
    pk = BigAutoField()
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    radius_deg = FloatField(null=True)
    merit = FloatField(null=True)
    n_exposures = IntegerField(null=True)
    mjd_start = FloatField(null=True)
    mjd_end = FloatField(null=True)
    date_added = DateField(null=True)
    active = BooleanField(null=False)

    class Meta:
        table_name = "veto_location"
