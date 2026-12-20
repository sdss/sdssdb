#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# @Author: José Sánchez-Gallego (gallegoj@uw.edu)
# @Date: 2026-11-24
# @Filename: catalogdb.py
# @License: BSD 3-clause (http://www.opensource.org/licenses/BSD-3-Clause)

from peewee import (
    AutoField,
    BigAutoField,
    BigIntegerField,
    BooleanField,
    DateTimeField,
    DoubleField,
    FloatField,
    ForeignKeyField,
    IntegerField,
    SmallIntegerField,
    TextField,
)
from playhouse.postgres_ext import ArrayField

from .. import BaseModel
from . import database


class CatalogdbModel(BaseModel):
    class Meta:
        database = database
        schema = "catalogdb"
        primary_key = False
        use_reflection = False


class TwoMassPSC(CatalogdbModel):
    ra = DoubleField(null=True)
    decl = DoubleField(null=True)
    err_maj = FloatField(null=True)
    err_min = FloatField(null=True)
    err_ang = SmallIntegerField(null=True)
    j_m = FloatField(null=True, index=True)
    j_cmsig = FloatField(null=True)
    j_msigcom = FloatField(null=True)
    j_snr = FloatField(null=True)
    h_m = FloatField(null=True, index=True)
    h_cmsig = FloatField(null=True)
    h_msigcom = FloatField(null=True)
    h_snr = FloatField(null=True)
    k_m = FloatField(null=True, index=True)
    k_cmsig = FloatField(null=True)
    k_msigcom = FloatField(null=True)
    k_snr = FloatField(null=True)
    ph_qual = TextField(null=True, index=True)
    rd_flg = TextField(null=True, index=True)
    bl_flg = TextField(null=True)
    cc_flg = TextField(null=True, index=True)
    ndet = TextField(null=True)
    prox = FloatField(null=True)
    pxpa = SmallIntegerField(null=True)
    pxcntr = IntegerField(null=True)
    gal_contam = SmallIntegerField(null=True, index=True)
    mp_flg = SmallIntegerField(null=True)
    pts_key = IntegerField(primary_key=True)
    hemis = TextField(null=True)
    date = TextField(null=True)
    scan = SmallIntegerField(null=True)
    glon = FloatField(null=True)
    glat = FloatField(null=True)
    x_scan = FloatField(null=True)
    jdate = DoubleField(null=True, index=True)
    j_psfchi = FloatField(null=True)
    h_psfchi = FloatField(null=True)
    k_psfchi = FloatField(null=True)
    j_m_stdap = FloatField(null=True)
    j_msig_stdap = FloatField(null=True)
    h_m_stdap = FloatField(null=True)
    h_msig_stdap = FloatField(null=True)
    k_m_stdap = FloatField(null=True)
    k_msig_stdap = FloatField(null=True)
    dist_edge_ns = IntegerField(null=True)
    dist_edge_ew = IntegerField(null=True)
    dist_edge_flg = TextField(null=True)
    dup_src = SmallIntegerField(null=True)
    use_src = SmallIntegerField(null=True)
    a = TextField(null=True)
    dist_opt = FloatField(null=True)
    phi_opt = SmallIntegerField(null=True)
    b_m_opt = FloatField(null=True)
    vr_m_opt = FloatField(null=True)
    nopt_mchs = SmallIntegerField(null=True)
    ext_key = IntegerField(null=True)
    scan_key = IntegerField(null=True)
    coadd_key = IntegerField(null=True)
    coadd = SmallIntegerField(null=True)
    designation = TextField(null=True, index=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "twomass_psc"


class AllWise(CatalogdbModel):
    designation = TextField(null=True, index=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    sigra = DoubleField(null=True)
    sigdec = DoubleField(null=True)
    sigradec = DoubleField(null=True)
    glon = DoubleField(null=True)
    glat = DoubleField(null=True)
    elon = DoubleField(null=True)
    elat = DoubleField(null=True)
    wx = DoubleField(null=True)
    wy = DoubleField(null=True)
    cntr = BigIntegerField(primary_key=True)
    source_id = TextField(null=True)
    coadd_id = TextField(null=True)
    src = IntegerField(null=True)
    w1mpro = DoubleField(null=True, index=True)
    w1sigmpro = DoubleField(null=True, index=True)
    w1snr = DoubleField(null=True)
    w1rchi2 = FloatField(null=True)
    w2mpro = DoubleField(null=True, index=True)
    w2sigmpro = DoubleField(null=True, index=True)
    w2snr = DoubleField(null=True)
    w2rchi2 = FloatField(null=True)
    w3mpro = DoubleField(null=True, index=True)
    w3sigmpro = DoubleField(null=True, index=True)
    w3snr = DoubleField(null=True)
    w3rchi2 = FloatField(null=True)
    w4mpro = DoubleField(null=True)
    w4sigmpro = DoubleField(null=True)
    w4snr = DoubleField(null=True)
    w4rchi2 = FloatField(null=True)
    rchi2 = FloatField(null=True)
    nb = IntegerField(null=True)
    na = IntegerField(null=True)
    w1sat = DoubleField(null=True)
    w2sat = DoubleField(null=True)
    w3sat = DoubleField(null=True)
    w4sat = DoubleField(null=True)
    satnum = TextField(null=True)
    ra_pm = DoubleField(null=True)
    dec_pm = DoubleField(null=True)
    sigra_pm = DoubleField(null=True)
    sigdec_pm = DoubleField(null=True)
    sigradec_pm = DoubleField(null=True)
    pmra = IntegerField(null=True)
    sigpmra = IntegerField(null=True)
    pmdec = IntegerField(null=True)
    sigpmdec = IntegerField(null=True)
    w1rchi2_pm = FloatField(null=True)
    w2rchi2_pm = FloatField(null=True)
    w3rchi2_pm = FloatField(null=True)
    w4rchi2_pm = FloatField(null=True)
    rchi2_pm = FloatField(null=True)
    pmcode = TextField(null=True)
    cc_flags = TextField(null=True)
    rel = TextField(null=True)
    ext_flg = IntegerField(null=True)
    var_flg = TextField(null=True)
    ph_qual = TextField(null=True, index=True)
    det_bit = IntegerField(null=True)
    moon_lev = TextField(null=True)
    w1nm = IntegerField(null=True)
    w1m = IntegerField(null=True)
    w2nm = IntegerField(null=True)
    w2m = IntegerField(null=True)
    w3nm = IntegerField(null=True)
    w3m = IntegerField(null=True)
    w4nm = IntegerField(null=True)
    w4m = IntegerField(null=True)
    w1cov = DoubleField(null=True)
    w2cov = DoubleField(null=True)
    w3cov = DoubleField(null=True)
    w4cov = DoubleField(null=True)
    w1cc_map = IntegerField(null=True)
    w1cc_map_str = TextField(null=True)
    w2cc_map = IntegerField(null=True)
    w2cc_map_str = TextField(null=True)
    w3cc_map = IntegerField(null=True)
    w3cc_map_str = TextField(null=True)
    w4cc_map = IntegerField(null=True)
    w4cc_map_str = TextField(null=True)
    best_use_cntr = BigIntegerField(null=True)
    ngrp = SmallIntegerField(null=True)
    w1flux = FloatField(null=True)
    w1sigflux = FloatField(null=True)
    w1sky = DoubleField(null=True)
    w1sigsk = DoubleField(null=True)
    w1conf = DoubleField(null=True)
    w2flux = FloatField(null=True)
    w2sigflux = FloatField(null=True)
    w2sky = DoubleField(null=True)
    w2sigsk = DoubleField(null=True)
    w2conf = DoubleField(null=True)
    w3flux = FloatField(null=True)
    w3sigflux = FloatField(null=True)
    w3sky = DoubleField(null=True)
    w3sigsk = DoubleField(null=True)
    w3conf = DoubleField(null=True)
    w4flux = FloatField(null=True)
    w4sigflux = FloatField(null=True)
    w4sky = DoubleField(null=True)
    w4sigsk = DoubleField(null=True)
    w4conf = DoubleField(null=True)
    w1mag = DoubleField(null=True)
    w1sigm = DoubleField(null=True)
    w1flg = IntegerField(null=True)
    w1mcor = DoubleField(null=True)
    w2mag = DoubleField(null=True)
    w2sigm = DoubleField(null=True)
    w2flg = IntegerField(null=True)
    w2mcor = DoubleField(null=True)
    w3mag = DoubleField(null=True)
    w3sigm = DoubleField(null=True)
    w3flg = IntegerField(null=True)
    w3mcor = DoubleField(null=True)
    w4mag = DoubleField(null=True)
    w4sigm = DoubleField(null=True)
    w4flg = IntegerField(null=True)
    w4mcor = DoubleField(null=True)
    w1mag_1 = DoubleField(null=True)
    w1sigm_1 = DoubleField(null=True)
    w1flg_1 = IntegerField(null=True)
    w2mag_1 = DoubleField(null=True)
    w2sigm_1 = DoubleField(null=True)
    w2flg_1 = IntegerField(null=True)
    w3mag_1 = DoubleField(null=True)
    w3sigm_1 = DoubleField(null=True)
    w3flg_1 = IntegerField(null=True)
    w4mag_1 = DoubleField(null=True)
    w4sigm_1 = DoubleField(null=True)
    w4flg_1 = IntegerField(null=True)
    w1mag_2 = DoubleField(null=True)
    w1sigm_2 = DoubleField(null=True)
    w1flg_2 = IntegerField(null=True)
    w2mag_2 = DoubleField(null=True)
    w2sigm_2 = DoubleField(null=True)
    w2flg_2 = IntegerField(null=True)
    w3mag_2 = DoubleField(null=True)
    w3sigm_2 = DoubleField(null=True)
    w3flg_2 = IntegerField(null=True)
    w4mag_2 = DoubleField(null=True)
    w4sigm_2 = DoubleField(null=True)
    w4flg_2 = IntegerField(null=True)
    w1mag_3 = DoubleField(null=True)
    w1sigm_3 = DoubleField(null=True)
    w1flg_3 = IntegerField(null=True)
    w2mag_3 = DoubleField(null=True)
    w2sigm_3 = DoubleField(null=True)
    w2flg_3 = IntegerField(null=True)
    w3mag_3 = DoubleField(null=True)
    w3sigm_3 = DoubleField(null=True)
    w3flg_3 = IntegerField(null=True)
    w4mag_3 = DoubleField(null=True)
    w4sigm_3 = DoubleField(null=True)
    w4flg_3 = IntegerField(null=True)
    w1mag_4 = DoubleField(null=True)
    w1sigm_4 = DoubleField(null=True)
    w1flg_4 = IntegerField(null=True)
    w2mag_4 = DoubleField(null=True)
    w2sigm_4 = DoubleField(null=True)
    w2flg_4 = IntegerField(null=True)
    w3mag_4 = DoubleField(null=True)
    w3sigm_4 = DoubleField(null=True)
    w3flg_4 = IntegerField(null=True)
    w4mag_4 = DoubleField(null=True)
    w4sigm_4 = DoubleField(null=True)
    w4flg_4 = IntegerField(null=True)
    w1mag_5 = DoubleField(null=True)
    w1sigm_5 = DoubleField(null=True)
    w1flg_5 = IntegerField(null=True)
    w2mag_5 = DoubleField(null=True)
    w2sigm_5 = DoubleField(null=True)
    w2flg_5 = IntegerField(null=True)
    w3mag_5 = DoubleField(null=True)
    w3sigm_5 = DoubleField(null=True)
    w3flg_5 = IntegerField(null=True)
    w4mag_5 = DoubleField(null=True)
    w4sigm_5 = DoubleField(null=True)
    w4flg_5 = IntegerField(null=True)
    w1mag_6 = DoubleField(null=True)
    w1sigm_6 = DoubleField(null=True)
    w1flg_6 = IntegerField(null=True)
    w2mag_6 = DoubleField(null=True)
    w2sigm_6 = DoubleField(null=True)
    w2flg_6 = IntegerField(null=True)
    w3mag_6 = DoubleField(null=True)
    w3sigm_6 = DoubleField(null=True)
    w3flg_6 = IntegerField(null=True)
    w4mag_6 = DoubleField(null=True)
    w4sigm_6 = DoubleField(null=True)
    w4flg_6 = IntegerField(null=True)
    w1mag_7 = DoubleField(null=True)
    w1sigm_7 = DoubleField(null=True)
    w1flg_7 = IntegerField(null=True)
    w2mag_7 = DoubleField(null=True)
    w2sigm_7 = DoubleField(null=True)
    w2flg_7 = IntegerField(null=True)
    w3mag_7 = DoubleField(null=True)
    w3sigm_7 = DoubleField(null=True)
    w3flg_7 = IntegerField(null=True)
    w4mag_7 = DoubleField(null=True)
    w4sigm_7 = DoubleField(null=True)
    w4flg_7 = IntegerField(null=True)
    w1mag_8 = DoubleField(null=True)
    w1sigm_8 = DoubleField(null=True)
    w1flg_8 = IntegerField(null=True)
    w2mag_8 = DoubleField(null=True)
    w2sigm_8 = DoubleField(null=True)
    w2flg_8 = IntegerField(null=True)
    w3mag_8 = DoubleField(null=True)
    w3sigm_8 = DoubleField(null=True)
    w3flg_8 = IntegerField(null=True)
    w4mag_8 = DoubleField(null=True)
    w4sigm_8 = DoubleField(null=True)
    w4flg_8 = IntegerField(null=True)
    w1magp = DoubleField(null=True)
    w1sigp1 = DoubleField(null=True)
    w1sigp2 = DoubleField(null=True)
    w1k = DoubleField(null=True)
    w1ndf = IntegerField(null=True)
    w1mlq = DoubleField(null=True)
    w1mjdmin = DoubleField(null=True)
    w1mjdmax = DoubleField(null=True)
    w1mjdmean = DoubleField(null=True)
    w2magp = DoubleField(null=True)
    w2sigp1 = DoubleField(null=True)
    w2sigp2 = DoubleField(null=True)
    w2k = DoubleField(null=True)
    w2ndf = IntegerField(null=True)
    w2mlq = DoubleField(null=True)
    w2mjdmin = DoubleField(null=True)
    w2mjdmax = DoubleField(null=True)
    w2mjdmean = DoubleField(null=True)
    w3magp = DoubleField(null=True)
    w3sigp1 = DoubleField(null=True)
    w3sigp2 = DoubleField(null=True)
    w3k = DoubleField(null=True)
    w3ndf = IntegerField(null=True)
    w3mlq = DoubleField(null=True)
    w3mjdmin = DoubleField(null=True)
    w3mjdmax = DoubleField(null=True)
    w3mjdmean = DoubleField(null=True)
    w4magp = DoubleField(null=True)
    w4sigp1 = DoubleField(null=True)
    w4sigp2 = DoubleField(null=True)
    w4k = DoubleField(null=True)
    w4ndf = IntegerField(null=True)
    w4mlq = DoubleField(null=True)
    w4mjdmin = DoubleField(null=True)
    w4mjdmax = DoubleField(null=True)
    w4mjdmean = DoubleField(null=True)
    rho12 = IntegerField(null=True)
    rho23 = IntegerField(null=True)
    rho34 = IntegerField(null=True)
    q12 = IntegerField(null=True)
    q23 = IntegerField(null=True)
    q34 = IntegerField(null=True)
    xscprox = DoubleField(null=True)
    w1rsemi = DoubleField(null=True)
    w1ba = DoubleField(null=True)
    w1pa = DoubleField(null=True)
    w1gmag = DoubleField(null=True)
    w1gerr = DoubleField(null=True)
    w1gflg = IntegerField(null=True)
    w2rsemi = DoubleField(null=True)
    w2ba = DoubleField(null=True)
    w2pa = DoubleField(null=True)
    w2gmag = DoubleField(null=True)
    w2gerr = DoubleField(null=True)
    w2gflg = IntegerField(null=True)
    w3rsemi = DoubleField(null=True)
    w3ba = DoubleField(null=True)
    w3pa = DoubleField(null=True)
    w3gmag = DoubleField(null=True)
    w3gerr = DoubleField(null=True)
    w3gflg = IntegerField(null=True)
    w4rsemi = DoubleField(null=True)
    w4ba = DoubleField(null=True)
    w4pa = DoubleField(null=True)
    w4gmag = DoubleField(null=True)
    w4gerr = DoubleField(null=True)
    w4gflg = IntegerField(null=True)
    r_2mass = DoubleField(null=True)
    pa_2mass = DoubleField(null=True)
    n_2mass = IntegerField(null=True)
    j_m_2mass = DoubleField(null=True)
    j_msig_2mass = DoubleField(null=True)
    h_m_2mass = DoubleField(null=True)
    h_msig_2mass = DoubleField(null=True)
    k_m_2mass = DoubleField(null=True)
    k_msig_2mass = DoubleField(null=True)
    x = DoubleField(null=True)
    y = DoubleField(null=True)
    z = DoubleField(null=True)
    spt_ind = IntegerField(null=True)
    htm20 = BigIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True)
    hats_npix = BigIntegerField(null=True)

    twomass_psc = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="tmass_key",
        backref="+",
        null=True,
    )

    class Meta:
        table_name = "allwise"


class unWISE(CatalogdbModel):
    x_w1 = DoubleField(null=True)
    x_w2 = DoubleField(null=True)
    y_w1 = DoubleField(null=True)
    y_w2 = DoubleField(null=True)
    flux_w1 = FloatField(null=True)
    flux_w2 = FloatField(null=True)
    dx_w1 = FloatField(null=True)
    dx_w2 = FloatField(null=True)
    dy_w1 = FloatField(null=True)
    dy_w2 = FloatField(null=True)
    dflux_w1 = FloatField(null=True)
    dflux_w2 = FloatField(null=True)
    qf_w1 = FloatField(null=True)
    qf_w2 = FloatField(null=True)
    rchi2_w1 = FloatField(null=True)
    rchi2_w2 = FloatField(null=True)
    fracflux_w1 = FloatField(null=True)
    fracflux_w2 = FloatField(null=True)
    fluxlbs_w1 = FloatField(null=True)
    fluxlbs_w2 = FloatField(null=True)
    dfluxlbs_w1 = FloatField(null=True)
    dfluxlbs_w2 = FloatField(null=True)
    fwhm_w1 = FloatField(null=True)
    fwhm_w2 = FloatField(null=True)
    spread_model_w1 = FloatField(null=True)
    spread_model_w2 = FloatField(null=True)
    dspread_model_w1 = FloatField(null=True)
    dspread_model_w2 = FloatField(null=True)
    sky_w1 = FloatField(null=True)
    sky_w2 = FloatField(null=True)
    ra12_w1 = DoubleField(null=True)
    ra12_w2 = DoubleField(null=True)
    dec12_w1 = DoubleField(null=True)
    dec12_w2 = DoubleField(null=True)
    coadd_id = TextField(null=True)
    unwise_detid_w1 = TextField(null=True)
    unwise_detid_w2 = TextField(null=True)
    nm_w1 = IntegerField(null=True)
    nm_w2 = IntegerField(null=True)
    primary12_w1 = IntegerField(null=True)
    primary12_w2 = IntegerField(null=True)
    flags_unwise_w1 = IntegerField(null=True)
    flags_unwise_w2 = IntegerField(null=True)
    flags_info_w1 = IntegerField(null=True)
    flags_info_w2 = IntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    primary_status = IntegerField(null=True)
    unwise_objid = TextField(primary_key=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "unwise"


class Gaia_DR3(CatalogdbModel):
    solution_id = BigIntegerField(null=True)
    designation = TextField(null=True)
    source_id = BigIntegerField(primary_key=True)
    random_index = BigIntegerField(null=True)
    ref_epoch = DoubleField(null=True)
    ra = DoubleField(null=True)
    ra_error = FloatField(null=True)
    dec = DoubleField(null=True)
    dec_error = FloatField(null=True)
    parallax = DoubleField(null=True, index=True)
    parallax_error = FloatField(null=True)
    parallax_over_error = FloatField(null=True, index=True)
    pm = FloatField(null=True)
    pmra = DoubleField(null=True)
    pmra_error = FloatField(null=True)
    pmdec = DoubleField(null=True)
    pmdec_error = FloatField(null=True)
    ra_dec_corr = FloatField(null=True)
    ra_parallax_corr = FloatField(null=True)
    ra_pmra_corr = FloatField(null=True)
    ra_pmdec_corr = FloatField(null=True)
    dec_parallax_corr = FloatField(null=True)
    dec_pmra_corr = FloatField(null=True)
    dec_pmdec_corr = FloatField(null=True)
    parallax_pmra_corr = FloatField(null=True)
    parallax_pmdec_corr = FloatField(null=True)
    pmra_pmdec_corr = FloatField(null=True)
    astrometric_n_obs_al = SmallIntegerField(null=True)
    astrometric_n_obs_ac = SmallIntegerField(null=True)
    astrometric_n_good_obs_al = SmallIntegerField(null=True)
    astrometric_n_bad_obs_al = SmallIntegerField(null=True)
    astrometric_gof_al = FloatField(null=True)
    astrometric_chi2_al = FloatField(null=True, index=True)
    astrometric_excess_noise = FloatField(null=True, index=True)
    astrometric_excess_noise_sig = FloatField(null=True)
    astrometric_params_solved = SmallIntegerField(null=True)
    astrometric_primary_flag = BooleanField(null=True)
    nu_eff_used_in_astrometry = FloatField(null=True)
    pseudocolour = FloatField(null=True)
    pseudocolour_error = FloatField(null=True)
    ra_pseudocolour_corr = FloatField(null=True)
    dec_pseudocolour_corr = FloatField(null=True)
    parallax_pseudocolour_corr = FloatField(null=True)
    pmra_pseudocolour_corr = FloatField(null=True)
    pmdec_pseudocolour_corr = FloatField(null=True)
    astrometric_matched_transits = SmallIntegerField(null=True)
    visibility_periods_used = SmallIntegerField(null=True)
    astrometric_sigma5d_max = FloatField(null=True)
    matched_transits = SmallIntegerField(null=True)
    new_matched_transits = SmallIntegerField(null=True)
    matched_transits_removed = SmallIntegerField(null=True)
    ipd_gof_harmonic_amplitude = FloatField(null=True)
    ipd_gof_harmonic_phase = FloatField(null=True)
    ipd_frac_multi_peak = SmallIntegerField(null=True)
    ipd_frac_odd_win = SmallIntegerField(null=True)
    ruwe = FloatField(null=True)
    scan_direction_strength_k1 = FloatField(null=True)
    scan_direction_strength_k2 = FloatField(null=True)
    scan_direction_strength_k3 = FloatField(null=True)
    scan_direction_strength_k4 = FloatField(null=True)
    scan_direction_mean_k1 = FloatField(null=True)
    scan_direction_mean_k2 = FloatField(null=True)
    scan_direction_mean_k3 = FloatField(null=True)
    scan_direction_mean_k4 = FloatField(null=True)
    duplicated_source = BooleanField(null=True)
    phot_g_n_obs = SmallIntegerField(null=True)
    phot_g_mean_flux = DoubleField(null=True)
    phot_g_mean_flux_error = FloatField(null=True)
    phot_g_mean_flux_over_error = FloatField(null=True)
    phot_g_mean_mag = FloatField(null=True)
    phot_bp_n_obs = SmallIntegerField(null=True)
    phot_bp_mean_flux = DoubleField(null=True)
    phot_bp_mean_flux_error = FloatField(null=True)
    phot_bp_mean_flux_over_error = FloatField(null=True)
    phot_bp_mean_mag = FloatField(null=True)
    phot_rp_n_obs = SmallIntegerField(null=True)
    phot_rp_mean_flux = DoubleField(null=True)
    phot_rp_mean_flux_error = FloatField(null=True)
    phot_rp_mean_flux_over_error = FloatField(null=True)
    phot_rp_mean_mag = FloatField(null=True)
    phot_bp_rp_excess_factor = FloatField(null=True)
    phot_bp_n_contaminated_transits = SmallIntegerField(null=True)
    phot_bp_n_blended_transits = SmallIntegerField(null=True)
    phot_rp_n_contaminated_transits = SmallIntegerField(null=True)
    phot_rp_n_blended_transits = SmallIntegerField(null=True)
    phot_proc_mode = SmallIntegerField(null=True)
    bp_rp = FloatField(null=True, index=True)
    bp_g = FloatField(null=True, index=True)
    g_rp = FloatField(null=True, index=True)
    radial_velocity = FloatField(null=True)
    radial_velocity_error = FloatField(null=True)
    rv_method_used = SmallIntegerField(null=True)
    rv_nb_transits = SmallIntegerField(null=True)
    rv_nb_deblended_transits = SmallIntegerField(null=True)
    rv_visibility_periods_used = SmallIntegerField(null=True)
    rv_expected_sig_to_noise = FloatField(null=True)
    rv_renormalised_gof = FloatField(null=True)
    rv_chisq_pvalue = FloatField(null=True)
    rv_time_duration = FloatField(null=True)
    rv_amplitude_robust = FloatField(null=True)
    rv_template_teff = FloatField(null=True)
    rv_template_logg = FloatField(null=True)
    rv_template_fe_h = FloatField(null=True)
    rv_atm_param_origin = SmallIntegerField(null=True)
    vbroad = FloatField(null=True)
    vbroad_error = FloatField(null=True)
    vbroad_nb_transits = SmallIntegerField(null=True)
    grvs_mag = FloatField(null=True)
    grvs_mag_error = FloatField(null=True)
    grvs_mag_nb_transits = SmallIntegerField(null=True)
    rvs_spec_sig_to_noise = FloatField(null=True)
    phot_variable_flag = TextField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    ecl_lon = DoubleField(null=True)
    ecl_lat = DoubleField(null=True)
    in_qso_candidates = BooleanField(null=True)
    in_galaxy_candidates = BooleanField(null=True)
    non_single_star = SmallIntegerField(null=True)
    has_xp_continuous = BooleanField(null=True)
    has_xp_sampled = BooleanField(null=True)
    has_rvs = BooleanField(null=True)
    has_epoch_photometry = BooleanField(null=True)
    has_epoch_rv = BooleanField(null=True)
    has_mcmc_gspphot = BooleanField(null=True)
    has_mcmc_msc = BooleanField(null=True)
    in_andromeda_survey = BooleanField(null=True)
    classprob_dsc_combmod_quasar = FloatField(null=True)
    classprob_dsc_combmod_galaxy = FloatField(null=True)
    classprob_dsc_combmod_star = FloatField(null=True)
    teff_gspphot = FloatField(null=True)
    teff_gspphot_lower = FloatField(null=True)
    teff_gspphot_upper = FloatField(null=True)
    logg_gspphot = FloatField(null=True)
    logg_gspphot_lower = FloatField(null=True)
    logg_gspphot_upper = FloatField(null=True)
    mh_gspphot = FloatField(null=True)
    mh_gspphot_lower = FloatField(null=True)
    mh_gspphot_upper = FloatField(null=True)
    distance_gspphot = FloatField(null=True)
    distance_gspphot_lower = FloatField(null=True)
    distance_gspphot_upper = FloatField(null=True)
    azero_gspphot = FloatField(null=True)
    azero_gspphot_lower = FloatField(null=True)
    azero_gspphot_upper = FloatField(null=True)
    ag_gspphot = FloatField(null=True)
    ag_gspphot_lower = FloatField(null=True)
    ag_gspphot_upper = FloatField(null=True)
    ebpminrp_gspphot = FloatField(null=True)
    ebpminrp_gspphot_lower = FloatField(null=True)
    ebpminrp_gspphot_upper = FloatField(null=True)
    libname_gspphot = TextField(null=True)
    healpix_29 = BigIntegerField(null=True)
    hats_norder = SmallIntegerField(null=True)
    hats_dir = BigIntegerField(null=True)
    hats_npix = BigIntegerField(null=True)

    class Meta:
        table_name = "gaia_dr3_source"


class Gaia_dr3_allwise_best_neighbour(CatalogdbModel):
    angular_distance = FloatField(null=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    allwise_oid = BigIntegerField(null=True, index=True)
    number_of_neighbours = SmallIntegerField(null=True)
    number_of_mates = SmallIntegerField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )
    allwise = ForeignKeyField(
        AllWise,
        field="designation",
        column_name="original_ext_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_allwise_best_neighbour"


class Gaia_dr3_allwise_neighbourhood(CatalogdbModel):
    angular_distance = FloatField(null=True, index=True)
    score = DoubleField(null=True, index=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    allwise_oid = BigIntegerField(null=True, index=True)
    id = AutoField()

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )
    allwise = ForeignKeyField(
        AllWise,
        field="designation",
        column_name="original_ext_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_allwise_neighbourhood"


class Gaia_dr3_tmass_psc_xsc_best_neighbour(CatalogdbModel):
    angular_distance = FloatField(null=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    clean_tmass_psc_xsc_oid = BigIntegerField(null=True, index=True)
    number_of_neighbours = SmallIntegerField(null=True)
    number_of_mates = SmallIntegerField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )
    twomass_psc = ForeignKeyField(
        TwoMassPSC,
        field="designation",
        column_name="original_ext_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_tmass_psc_xsc_best_neighbour"


class Gaia_dr3_tmass_psc_xsc_neighbourhood(CatalogdbModel):
    angular_distance = FloatField(null=True, index=True)
    score = DoubleField(null=True, index=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    clean_tmass_psc_xsc_oid = BigIntegerField(null=True, index=True)
    id = AutoField()

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )
    twomass_psc = ForeignKeyField(
        TwoMassPSC,
        field="designation",
        column_name="original_ext_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_tmass_psc_xsc_neighbourhood"


class Gaia_dr3_tycho2tdsc_merge_best_neighbour(CatalogdbModel):
    original_ext_source_id = TextField(null=True, index=True)
    angular_distance = FloatField(null=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    tycho2tdsc_merge_oid = BigIntegerField(null=True, index=True)
    number_of_neighbours = SmallIntegerField(null=True)
    id = AutoField()

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_tycho2tdsc_merge_best_neighbour"


class Gaia_dr3_tycho2tdsc_merge_neighbourhood(CatalogdbModel):
    original_ext_source_id = TextField(null=True, index=True)
    angular_distance = FloatField(null=True, index=True)
    score = DoubleField(null=True, index=True)
    xm_flag = SmallIntegerField(null=True, index=True)
    tycho2tdsc_merge_oid = BigIntegerField(null=True, index=True)
    id = AutoField()

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_tycho2tdsc_merge_neighbourhood"


class Gaia_dr3_total_galactic_extinction_map_opt(CatalogdbModel):
    solution_id = BigIntegerField(null=True)
    healpix_id = BigIntegerField(null=True, index=True)
    a0 = FloatField(null=True, index=True)
    a0_uncertainty = FloatField(null=True)
    num_tracers_used = IntegerField(null=True)
    status = SmallIntegerField(null=True, index=True)
    optimum_hpx_level = SmallIntegerField(null=True, index=True)
    id = AutoField()

    class Meta:
        table_name = "gaia_dr3_total_galactic_extinction_map_opt"


class Gaia_dr3_vari_summary(CatalogdbModel):
    solution_id = BigIntegerField(null=True)
    num_selected_g_fov = SmallIntegerField(null=True)
    mean_obs_time_g_fov = DoubleField(null=True)
    time_duration_g_fov = FloatField(null=True)
    min_mag_g_fov = FloatField(null=True)
    max_mag_g_fov = FloatField(null=True)
    mean_mag_g_fov = FloatField(null=True)
    median_mag_g_fov = FloatField(null=True)
    range_mag_g_fov = FloatField(null=True)
    trimmed_range_mag_g_fov = FloatField(null=True)
    std_dev_mag_g_fov = FloatField(null=True)
    skewness_mag_g_fov = FloatField(null=True)
    kurtosis_mag_g_fov = FloatField(null=True)
    mad_mag_g_fov = FloatField(null=True)
    abbe_mag_g_fov = FloatField(null=True)
    iqr_mag_g_fov = FloatField(null=True)
    stetson_mag_g_fov = FloatField(null=True)
    std_dev_over_rms_err_mag_g_fov = FloatField(null=True)
    outlier_median_g_fov = FloatField(null=True)
    num_selected_bp = SmallIntegerField(null=True)
    mean_obs_time_bp = DoubleField(null=True)
    time_duration_bp = FloatField(null=True)
    min_mag_bp = FloatField(null=True)
    max_mag_bp = FloatField(null=True)
    mean_mag_bp = FloatField(null=True)
    median_mag_bp = FloatField(null=True)
    range_mag_bp = FloatField(null=True)
    trimmed_range_mag_bp = FloatField(null=True)
    std_dev_mag_bp = FloatField(null=True)
    skewness_mag_bp = FloatField(null=True)
    kurtosis_mag_bp = FloatField(null=True)
    mad_mag_bp = FloatField(null=True)
    abbe_mag_bp = FloatField(null=True)
    iqr_mag_bp = FloatField(null=True)
    stetson_mag_bp = FloatField(null=True)
    std_dev_over_rms_err_mag_bp = FloatField(null=True)
    outlier_median_bp = FloatField(null=True)
    num_selected_rp = SmallIntegerField(null=True)
    mean_obs_time_rp = DoubleField(null=True)
    time_duration_rp = FloatField(null=True)
    min_mag_rp = FloatField(null=True)
    max_mag_rp = FloatField(null=True)
    mean_mag_rp = FloatField(null=True)
    median_mag_rp = FloatField(null=True)
    range_mag_rp = FloatField(null=True)
    trimmed_range_mag_rp = FloatField(null=True)
    std_dev_mag_rp = FloatField(null=True)
    skewness_mag_rp = FloatField(null=True)
    kurtosis_mag_rp = FloatField(null=True)
    mad_mag_rp = FloatField(null=True)
    abbe_mag_rp = FloatField(null=True)
    iqr_mag_rp = FloatField(null=True)
    stetson_mag_rp = FloatField(null=True)
    std_dev_over_rms_err_mag_rp = FloatField(null=True)
    outlier_median_rp = FloatField(null=True)
    in_vari_classification_result = BooleanField(null=True)
    in_vari_rrlyrae = BooleanField(null=True)
    in_vari_cepheid = BooleanField(null=True)
    in_vari_planetary_transit = BooleanField(null=True)
    in_vari_short_timescale = BooleanField(null=True)
    in_vari_long_period_variable = BooleanField(null=True)
    in_vari_eclipsing_binary = BooleanField(null=True)
    in_vari_rotation_modulation = BooleanField(null=True)
    in_vari_ms_oscillator = BooleanField(null=True)
    in_vari_agn = BooleanField(null=True)
    in_vari_microlensing = BooleanField(null=True)
    in_vari_compact_companion = BooleanField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )

    class Meta:
        table_name = "gaia_dr3_vari_summary"


class Gaia_dr3_xp_params(CatalogdbModel):
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    teff = FloatField(null=True, index=True)
    fe_h = FloatField(null=True, index=True)
    logg = FloatField(null=True, index=True)
    ext = FloatField(null=True)
    mod_parallax = FloatField(null=True)
    err_teff = FloatField(null=True)
    err_fe_h = FloatField(null=True)
    err_logg = FloatField(null=True)
    err_ext = FloatField(null=True)
    err_mod_parallax = FloatField(null=True)
    chi2_opt = FloatField(null=True)
    ln_prior = FloatField(null=True)
    teff_confidence = FloatField(null=True)
    feh_confidence = FloatField(null=True)
    logg_confidence = FloatField(null=True)
    quality_flags = SmallIntegerField(null=True, index=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        null=True,
    )

    class Meta:
        table_name = "gaia_dr3_xp_params"
        primary_key = False


class Gaia_dr3_xp_sampled_mean_spectrum(CatalogdbModel):
    solution_id = BigIntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    flux = ArrayField(field_class=FloatField, null=True)
    flux_error = ArrayField(field_class=FloatField, null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )

    class Meta:
        table_name = "gaia_dr3_xp_sampled_mean_spectrum"


class Gaia_dr3_xp_summary(CatalogdbModel):
    solution_id = BigIntegerField(null=True)
    bp_n_relevant_bases = SmallIntegerField(null=True)
    bp_relative_shrinking = FloatField(null=True)
    bp_n_measurements = SmallIntegerField(null=True)
    bp_n_rejected_measurements = SmallIntegerField(null=True)
    bp_standard_deviation = FloatField(null=True)
    bp_chi_squared = FloatField(null=True)
    bp_n_transits = SmallIntegerField(null=True)
    bp_n_contaminated_transits = SmallIntegerField(null=True)
    bp_n_blended_transits = SmallIntegerField(null=True)
    rp_n_relevant_bases = SmallIntegerField(null=True)
    rp_relative_shrinking = FloatField(null=True)
    rp_n_measurements = SmallIntegerField(null=True)
    rp_n_rejected_measurements = SmallIntegerField(null=True)
    rp_standard_deviation = FloatField(null=True)
    rp_chi_squared = FloatField(null=True)
    rp_n_transits = SmallIntegerField(null=True)
    rp_n_contaminated_transits = SmallIntegerField(null=True)
    rp_n_blended_transits = SmallIntegerField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )

    class Meta:
        table_name = "gaia_dr3_xp_summary"


class Tycho2(CatalogdbModel):
    tyc1 = IntegerField(null=True)
    tyc2 = IntegerField(null=True)
    tyc3 = IntegerField(null=True)
    pflag = TextField(null=True)
    ramdeg = DoubleField(null=True)
    demdeg = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmde = DoubleField(null=True)
    e_ramdeg = IntegerField(null=True)
    e_demdeg = IntegerField(null=True)
    e_pmra = DoubleField(null=True)
    e_pmde = DoubleField(null=True)
    epram = DoubleField(null=True)
    epdem = DoubleField(null=True)
    num = IntegerField(null=True)
    q_ramdeg = DoubleField(null=True)
    q_demdeg = DoubleField(null=True)
    q_pmra = DoubleField(null=True)
    q_pmde = DoubleField(null=True)
    btmag = FloatField(null=True, index=True)
    e_btmag = FloatField(null=True)
    vtmag = FloatField(null=True, index=True)
    e_vtmag = FloatField(null=True)
    prox = IntegerField(null=True)
    tyc = TextField(null=True)
    hip = BigIntegerField(null=True)
    ccdm = TextField(null=True)
    radeg = DoubleField(null=True)
    dedeg = DoubleField(null=True)
    epra_1990 = DoubleField(null=True)
    epde_1990 = DoubleField(null=True)
    e_radeg = DoubleField(null=True)
    e_dedeg = DoubleField(null=True)
    posflg = TextField(null=True)
    corr = FloatField(null=True)
    flag = TextField(null=True)
    mflag = TextField(null=True)
    designation = TextField(null=True, index=True)
    tycid = IntegerField(primary_key=True)
    obs_epoch = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_xmatch = ForeignKeyField(
        Gaia_dr3_tycho2tdsc_merge_best_neighbour,
        field="original_ext_source_id",
        column_name="designation2",
        backref="+",
        null=True,
    )

    class Meta:
        table_name = "tycho2"


class Gaia_unWISE_AGN(CatalogdbModel):
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    gaia_sourceid = BigIntegerField(primary_key=True)
    plx = DoubleField(null=True)
    plx_err = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmra_err = DoubleField(null=True)
    pmdec = DoubleField(null=True)
    pmdec_err = DoubleField(null=True)
    plxsig = DoubleField(null=True)
    pmsig = DoubleField(null=True)
    ebv = DoubleField(null=True)
    n_obs = IntegerField(null=True)
    g = DoubleField(null=True)
    bp = DoubleField(null=True)
    rp = DoubleField(null=True)
    w1 = DoubleField(null=True)
    w2 = DoubleField(null=True)
    bp_g = DoubleField(null=True)
    bp_rp = DoubleField(null=True)
    g_rp = DoubleField(null=True)
    g_w1 = DoubleField(null=True)
    gw_sep = DoubleField(null=True)
    w1_w2 = DoubleField(null=True)
    g_var = DoubleField(null=True)
    bprp_ef = DoubleField(null=True)
    aen = DoubleField(null=True)
    gof = DoubleField(null=True)
    cnt1 = IntegerField(null=True)
    cnt2 = IntegerField(null=True)
    cnt4 = IntegerField(null=True)
    cnt8 = IntegerField(null=True)
    cnt16 = IntegerField(null=True)
    cnt32 = IntegerField(null=True)
    phot_z = DoubleField(null=True)
    prob_rf = DoubleField(null=True)

    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "gaia_unwise_agn"


class Quaia_G20_0(CatalogdbModel):
    redshift_quaia = DoubleField(null=True)
    redshift_quaia_err = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    phot_g_mean_mag = FloatField(null=True)
    phot_bp_mean_mag = FloatField(null=True)
    phot_rp_mean_mag = FloatField(null=True)
    mag_w1_vg = DoubleField(null=True)
    mag_w2_vg = DoubleField(null=True)
    pm = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmdec = DoubleField(null=True)
    pmra_error = FloatField(null=True)
    pmdec_error = FloatField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )
    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "quaia_g20_0"


class Quaia_G20_5(CatalogdbModel):
    redshift_quaia = DoubleField(null=True)
    redshift_quaia_err = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    phot_g_mean_mag = FloatField(null=True)
    phot_bp_mean_mag = FloatField(null=True)
    phot_rp_mean_mag = FloatField(null=True)
    mag_w1_vg = DoubleField(null=True)
    mag_w2_vg = DoubleField(null=True)
    pm = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmdec = DoubleField(null=True)
    pmra_error = FloatField(null=True)
    pmdec_error = FloatField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )
    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "quaia_g20_5"


class Sagitta_EDR3(CatalogdbModel):
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    age = FloatField(null=True, index=True)
    age_std = DoubleField(null=True)
    pms = FloatField(null=True, index=True)
    pms_std = DoubleField(null=True)
    av = FloatField(null=True, index=True)
    av_std = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )

    class Meta:
        table_name = "sagitta_edr3"


class YSO_Kounkel_2020(CatalogdbModel):
    twomass = TextField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    parallax = FloatField(null=True)
    id = IntegerField(null=True)
    g = DoubleField(null=True)
    bp = DoubleField(null=True)
    rp = DoubleField(null=True)
    j = FloatField(null=True)
    h = FloatField(null=True)
    k = FloatField(null=True)
    age = DoubleField(null=True)
    eage = DoubleField(null=True)
    av = DoubleField(null=True)
    eav = DoubleField(null=True)
    dist = DoubleField(null=True)
    edist = DoubleField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        primary_key=True,
    )

    class Meta:
        table_name = "yso_kounkel_2020"


class GLIMPSE(CatalogdbModel):
    glimpse_id = BigIntegerField(primary_key=True)
    designation = TextField(null=True, index=True)
    tmass_designation = TextField(null=True, index=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    dl = DoubleField(null=True)
    db = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    dra = DoubleField(null=True)
    ddec = DoubleField(null=True)
    csf = IntegerField(null=True)
    mag_j = FloatField(null=True, index=True)
    dj_m = FloatField(null=True)
    mag_h = FloatField(null=True, index=True)
    dh_m = FloatField(null=True)
    mag_ks = FloatField(null=True, index=True)
    dks_m = FloatField(null=True)
    mag3_6 = FloatField(null=True, index=True)
    d3_6m = FloatField(null=True)
    mag4_5 = FloatField(null=True, index=True)
    d4_5m = FloatField(null=True)
    mag5_8 = FloatField(null=True, index=True)
    d5_8m = FloatField(null=True)
    mag8_0 = FloatField(null=True, index=True)
    d8_0m = FloatField(null=True)
    f_j = FloatField(null=True)
    df_j = FloatField(null=True)
    f_h = FloatField(null=True)
    df_h = FloatField(null=True)
    f_ks = FloatField(null=True)
    df_ks = FloatField(null=True)
    f3_6 = FloatField(null=True)
    df3_6 = FloatField(null=True)
    f4_5 = FloatField(null=True)
    df4_5 = FloatField(null=True)
    f5_8 = FloatField(null=True)
    df5_8 = FloatField(null=True)
    f8_0 = FloatField(null=True)
    df8_0 = FloatField(null=True)
    rms_f3_6 = FloatField(null=True)
    rms_f4_5 = FloatField(null=True)
    rms_f5_8 = FloatField(null=True)
    rms_f8_0 = FloatField(null=True)
    sky_3_6 = FloatField(null=True)
    sky_4_5 = FloatField(null=True)
    sky_5_8 = FloatField(null=True)
    sky_8_0 = FloatField(null=True)
    sn_j = FloatField(null=True)
    sn_h = FloatField(null=True)
    sn_ks = FloatField(null=True)
    sn_3_6 = FloatField(null=True)
    sn_4_5 = FloatField(null=True)
    sn_5_8 = FloatField(null=True)
    sn_8_0 = FloatField(null=True)
    dens_3_6 = FloatField(null=True)
    dens_4_5 = FloatField(null=True)
    dens_5_8 = FloatField(null=True)
    dens_8_0 = FloatField(null=True)
    m3_6 = IntegerField(null=True)
    m4_5 = IntegerField(null=True)
    m5_8 = IntegerField(null=True)
    m8_0 = IntegerField(null=True)
    n3_6 = IntegerField(null=True)
    n4_5 = IntegerField(null=True)
    n5_8 = IntegerField(null=True)
    n8_0 = IntegerField(null=True)
    sqf_j = IntegerField(null=True)
    sqf_h = IntegerField(null=True)
    sqf_ks = IntegerField(null=True)
    sqf_3_6 = IntegerField(null=True)
    sqf_4_5 = IntegerField(null=True)
    sqf_5_8 = IntegerField(null=True)
    sqf_8_0 = IntegerField(null=True)
    mf3_6 = IntegerField(null=True)
    mf4_5 = IntegerField(null=True)
    mf5_8 = IntegerField(null=True)
    mf8_0 = IntegerField(null=True)
    survey = TextField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    twomass = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="tmass_cntr",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "glimpse"


class GLIMPSE_Proper(CatalogdbModel):
    designation = TextField(primary_key=True)
    tmass_designation = TextField(null=True)
    tmass_cntr = BigIntegerField(null=True, index=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    dl = DoubleField(null=True)
    db = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    dra = DoubleField(null=True)
    ddec = DoubleField(null=True)
    csf = BigIntegerField(null=True)
    mag_j = DoubleField(null=True, index=True)
    dj_m = DoubleField(null=True)
    mag_h = DoubleField(null=True, index=True)
    dh_m = DoubleField(null=True)
    mag_ks = DoubleField(null=True, index=True)
    dks_m = DoubleField(null=True)
    mag3_6 = DoubleField(null=True, index=True)
    d3_6m = DoubleField(null=True)
    mag4_5 = DoubleField(null=True, index=True)
    d4_5m = DoubleField(null=True)
    mag5_8 = DoubleField(null=True, index=True)
    d5_8m = DoubleField(null=True)
    mag8_0 = DoubleField(null=True, index=True)
    d8_0m = DoubleField(null=True)
    f_j = DoubleField(null=True)
    df_j = DoubleField(null=True)
    f_h = DoubleField(null=True)
    df_h = DoubleField(null=True)
    f_ks = DoubleField(null=True)
    df_ks = DoubleField(null=True)
    f3_6 = DoubleField(null=True)
    df3_6 = DoubleField(null=True)
    f4_5 = DoubleField(null=True)
    df4_5 = DoubleField(null=True)
    f5_8 = DoubleField(null=True)
    df5_8 = DoubleField(null=True)
    f8_0 = DoubleField(null=True)
    df8_0 = DoubleField(null=True)
    rms_f3_6 = DoubleField(null=True)
    rms_f4_5 = DoubleField(null=True)
    rms_f5_8 = DoubleField(null=True)
    rms_f8_0 = DoubleField(null=True)
    sky_3_6 = DoubleField(null=True)
    sky_4_5 = DoubleField(null=True)
    sky_5_8 = DoubleField(null=True)
    sky_8_0 = DoubleField(null=True)
    sn_j = DoubleField(null=True)
    sn_h = DoubleField(null=True)
    sn_ks = DoubleField(null=True)
    sn_3_6 = DoubleField(null=True)
    sn_4_5 = DoubleField(null=True)
    sn_5_8 = DoubleField(null=True)
    sn_8_0 = DoubleField(null=True)
    dens_3_6 = DoubleField(null=True)
    dens_4_5 = DoubleField(null=True)
    dens_5_8 = DoubleField(null=True)
    dens_8_0 = DoubleField(null=True)
    m3_6 = BigIntegerField(null=True)
    m4_5 = BigIntegerField(null=True)
    m5_8 = BigIntegerField(null=True)
    m8_0 = BigIntegerField(null=True)
    n3_6 = BigIntegerField(null=True)
    n4_5 = BigIntegerField(null=True)
    n5_8 = BigIntegerField(null=True)
    n8_0 = BigIntegerField(null=True)
    sqf_j = BigIntegerField(null=True)
    sqf_h = BigIntegerField(null=True)
    sqf_ks = BigIntegerField(null=True)
    sqf_3_6 = BigIntegerField(null=True)
    sqf_4_5 = BigIntegerField(null=True)
    sqf_5_8 = BigIntegerField(null=True)
    sqf_8_0 = BigIntegerField(null=True)
    mf3_6 = BigIntegerField(null=True)
    mf4_5 = BigIntegerField(null=True)
    mf5_8 = BigIntegerField(null=True)
    mf8_0 = BigIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True)
    hats_dir = BigIntegerField(null=True)
    hats_npix = BigIntegerField(null=True)

    twomass = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="tmass_cntr_sdss",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "glimpse_proper"


class APOGLIMPSE(CatalogdbModel):
    designation = TextField(primary_key=True)
    tmass_designation = TextField(null=True)
    tmass_cntr = BigIntegerField(null=True, index=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    dl = DoubleField(null=True)
    db = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    dra = DoubleField(null=True)
    ddec = DoubleField(null=True)
    csf = BigIntegerField(null=True)
    mag_j = DoubleField(null=True, index=True)
    dj_m = DoubleField(null=True)
    mag_h = DoubleField(null=True, index=True)
    dh_m = DoubleField(null=True)
    mag_ks = DoubleField(null=True, index=True)
    dks_m = DoubleField(null=True)
    mag3_6 = DoubleField(null=True, index=True)
    d3_6m = DoubleField(null=True)
    mag4_5 = DoubleField(null=True, index=True)
    d4_5m = DoubleField(null=True)
    mag5_8 = DoubleField(null=True, index=True)
    d5_8m = DoubleField(null=True)
    mag8_0 = DoubleField(null=True, index=True)
    d8_0m = DoubleField(null=True)
    f_j = DoubleField(null=True)
    df_j = DoubleField(null=True)
    f_h = DoubleField(null=True)
    df_h = DoubleField(null=True)
    f_ks = DoubleField(null=True)
    df_ks = DoubleField(null=True)
    f3_6 = DoubleField(null=True)
    df3_6 = DoubleField(null=True)
    f4_5 = DoubleField(null=True)
    df4_5 = DoubleField(null=True)
    f5_8 = DoubleField(null=True)
    df5_8 = DoubleField(null=True)
    f8_0 = DoubleField(null=True)
    df8_0 = DoubleField(null=True)
    rms_f3_6 = DoubleField(null=True)
    rms_f4_5 = DoubleField(null=True)
    rms_f5_8 = DoubleField(null=True)
    rms_f8_0 = DoubleField(null=True)
    sky_3_6 = DoubleField(null=True)
    sky_4_5 = DoubleField(null=True)
    sky_5_8 = DoubleField(null=True)
    sky_8_0 = DoubleField(null=True)
    sn_j = DoubleField(null=True)
    sn_h = DoubleField(null=True)
    sn_ks = DoubleField(null=True)
    sn_3_6 = DoubleField(null=True)
    sn_4_5 = DoubleField(null=True)
    sn_5_8 = DoubleField(null=True)
    sn_8_0 = DoubleField(null=True)
    dens_3_6 = DoubleField(null=True)
    dens_4_5 = DoubleField(null=True)
    dens_5_8 = DoubleField(null=True)
    dens_8_0 = DoubleField(null=True)
    m3_6 = BigIntegerField(null=True)
    m4_5 = BigIntegerField(null=True)
    m5_8 = BigIntegerField(null=True)
    m8_0 = BigIntegerField(null=True)
    n3_6 = BigIntegerField(null=True)
    n4_5 = BigIntegerField(null=True)
    n5_8 = BigIntegerField(null=True)
    n8_0 = BigIntegerField(null=True)
    sqf_j = BigIntegerField(null=True)
    sqf_h = BigIntegerField(null=True)
    sqf_ks = BigIntegerField(null=True)
    sqf_3_6 = BigIntegerField(null=True)
    sqf_4_5 = BigIntegerField(null=True)
    sqf_5_8 = BigIntegerField(null=True)
    sqf_8_0 = BigIntegerField(null=True)
    mf3_6 = BigIntegerField(null=True)
    mf4_5 = BigIntegerField(null=True)
    mf5_8 = BigIntegerField(null=True)
    mf8_0 = BigIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    twomass = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="tmass_cntr_sdss",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "apoglimpse"


class DeepGLIMPSE(CatalogdbModel):
    designation = TextField(primary_key=True)
    tmass_designation = TextField(null=True)
    tmass_cntr = BigIntegerField(null=True, index=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    dl = DoubleField(null=True)
    db = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    dra = DoubleField(null=True)
    ddec = DoubleField(null=True)
    csf = BigIntegerField(null=True)
    mag_j = DoubleField(null=True, index=True)
    dj_m = DoubleField(null=True)
    mag_h = DoubleField(null=True, index=True)
    dh_m = DoubleField(null=True)
    mag_ks = DoubleField(null=True, index=True)
    dks_m = DoubleField(null=True)
    mag3_6 = DoubleField(null=True, index=True)
    d3_6m = DoubleField(null=True)
    mag4_5 = DoubleField(null=True, index=True)
    d4_5m = DoubleField(null=True)
    mag5_8 = DoubleField(null=True, index=True)
    d5_8m = DoubleField(null=True)
    mag8_0 = DoubleField(null=True, index=True)
    d8_0m = DoubleField(null=True)
    f_j = DoubleField(null=True)
    df_j = DoubleField(null=True)
    f_h = DoubleField(null=True)
    df_h = DoubleField(null=True)
    f_ks = DoubleField(null=True)
    df_ks = DoubleField(null=True)
    f3_6 = DoubleField(null=True)
    df3_6 = DoubleField(null=True)
    f4_5 = DoubleField(null=True)
    df4_5 = DoubleField(null=True)
    f5_8 = DoubleField(null=True)
    df5_8 = DoubleField(null=True)
    f8_0 = DoubleField(null=True)
    df8_0 = DoubleField(null=True)
    rms_f3_6 = DoubleField(null=True)
    rms_f4_5 = DoubleField(null=True)
    rms_f5_8 = DoubleField(null=True)
    rms_f8_0 = DoubleField(null=True)
    sky_3_6 = DoubleField(null=True)
    sky_4_5 = DoubleField(null=True)
    sky_5_8 = DoubleField(null=True)
    sky_8_0 = DoubleField(null=True)
    sn_j = DoubleField(null=True)
    sn_h = DoubleField(null=True)
    sn_ks = DoubleField(null=True)
    sn_3_6 = DoubleField(null=True)
    sn_4_5 = DoubleField(null=True)
    sn_5_8 = DoubleField(null=True)
    sn_8_0 = DoubleField(null=True)
    dens_3_6 = DoubleField(null=True)
    dens_4_5 = DoubleField(null=True)
    dens_5_8 = DoubleField(null=True)
    dens_8_0 = DoubleField(null=True)
    m3_6 = BigIntegerField(null=True)
    m4_5 = BigIntegerField(null=True)
    m5_8 = BigIntegerField(null=True)
    m8_0 = BigIntegerField(null=True)
    n3_6 = BigIntegerField(null=True)
    n4_5 = BigIntegerField(null=True)
    n5_8 = BigIntegerField(null=True)
    n8_0 = BigIntegerField(null=True)
    sqf_j = BigIntegerField(null=True)
    sqf_h = BigIntegerField(null=True)
    sqf_ks = BigIntegerField(null=True)
    sqf_3_6 = BigIntegerField(null=True)
    sqf_4_5 = BigIntegerField(null=True)
    sqf_5_8 = BigIntegerField(null=True)
    sqf_8_0 = BigIntegerField(null=True)
    mf3_6 = BigIntegerField(null=True)
    mf4_5 = BigIntegerField(null=True)
    mf5_8 = BigIntegerField(null=True)
    mf8_0 = BigIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    twomass = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="tmass_cntr_sdss",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "deep_glimpse"


class HGE_GLIMPSE(CatalogdbModel):
    glimpse_designation = TextField(null=True)
    tmass_designation = TextField(null=True)
    tmass_cntr = BigIntegerField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    dl = DoubleField(null=True)
    db = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    dra = DoubleField(null=True)
    ddec = DoubleField(null=True)
    csf = BigIntegerField(null=True)
    mag_j = DoubleField(null=True)
    dj_m = DoubleField(null=True)
    mag_h = DoubleField(null=True)
    dh_m = DoubleField(null=True)
    mag_ks = DoubleField(null=True)
    dks_m = DoubleField(null=True)
    mag3_6 = DoubleField(null=True)
    d3_6m = DoubleField(null=True)
    mag4_5 = DoubleField(null=True)
    d4_5m = DoubleField(null=True)
    mag5_8 = DoubleField(null=True)
    d5_8m = DoubleField(null=True)
    mag8_0 = DoubleField(null=True)
    d8_0m = DoubleField(null=True)
    f_j = DoubleField(null=True)
    df_j = DoubleField(null=True)
    f_h = DoubleField(null=True)
    df_h = DoubleField(null=True)
    f_ks = DoubleField(null=True)
    df_ks = DoubleField(null=True)
    f3_6 = DoubleField(null=True)
    df3_6 = DoubleField(null=True)
    f4_5 = DoubleField(null=True)
    df4_5 = DoubleField(null=True)
    f5_8 = DoubleField(null=True)
    df5_8 = DoubleField(null=True)
    f8_0 = DoubleField(null=True)
    df8_0 = DoubleField(null=True)
    rms_f3_6 = DoubleField(null=True)
    rms_f4_5 = DoubleField(null=True)
    rms_f5_8 = DoubleField(null=True)
    rms_f8_0 = DoubleField(null=True)
    sky_3_6 = DoubleField(null=True)
    sky_4_5 = DoubleField(null=True)
    sky_5_8 = DoubleField(null=True)
    sky_8_0 = DoubleField(null=True)
    sn_j = DoubleField(null=True)
    sn_h = DoubleField(null=True)
    sn_ks = DoubleField(null=True)
    sn_3_6 = DoubleField(null=True)
    sn_4_5 = DoubleField(null=True)
    sn_5_8 = DoubleField(null=True)
    sn_8_0 = DoubleField(null=True)
    dens_3_6 = DoubleField(null=True)
    dens_4_5 = DoubleField(null=True)
    dens_5_8 = DoubleField(null=True)
    dens_8_0 = DoubleField(null=True)
    m3_6 = BigIntegerField(null=True)
    m4_5 = BigIntegerField(null=True)
    m5_8 = BigIntegerField(null=True)
    m8_0 = BigIntegerField(null=True)
    n3_6 = BigIntegerField(null=True)
    n4_5 = BigIntegerField(null=True)
    n5_8 = BigIntegerField(null=True)
    n8_0 = BigIntegerField(null=True)
    sqf_j = BigIntegerField(null=True)
    sqf_h = BigIntegerField(null=True)
    sqf_ks = BigIntegerField(null=True)
    sqf_3_6 = BigIntegerField(null=True)
    sqf_4_5 = BigIntegerField(null=True)
    sqf_5_8 = BigIntegerField(null=True)
    sqf_8_0 = BigIntegerField(null=True)
    mf3_6 = BigIntegerField(null=True)
    mf4_5 = BigIntegerField(null=True)
    mf5_8 = BigIntegerField(null=True)
    mf8_0 = BigIntegerField(null=True)
    survey = TextField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True)
    hats_dir = BigIntegerField(null=True)
    hats_npix = BigIntegerField(null=True)
    id = AutoField()

    class Meta:
        table_name = "hge_glimpse"


class HIC_v0(CatalogdbModel):
    hic_designation = TextField(primary_key=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    hpix = BigIntegerField(null=True)
    designation = TextField(null=True, index=True)
    jmag_native = FloatField(null=True)
    jerr = FloatField(null=True)
    hmag_native = FloatField(null=True)
    herr = FloatField(null=True)
    kmag_native = FloatField(null=True)
    kerr = FloatField(null=True)
    ph_qual = TextField(null=True)
    rd_flg = TextField(null=True)
    jmag = FloatField(null=True)
    hmag = FloatField(null=True, index=True)
    kmag = FloatField(null=True)
    native = TextField(null=True)
    nircatalog = TextField(null=True)
    nir_blend_h = FloatField(null=True)
    nir_blend_score = SmallIntegerField(null=True)
    nir_brightest_frac = FloatField(null=True)
    nir_catalog = TextField(null=True)
    nir_matched_2mass_index = BigIntegerField(null=True)
    nir_matched_deep_index = BigIntegerField(null=True)
    nir_merge_flag = TextField(null=True)
    nir_n_neighbors = IntegerField(null=True)
    nir_nearest_sep_arcsec = FloatField(null=True)
    nir_sourceid = BigIntegerField(null=True)
    ukidss_hclass = BigIntegerField(null=True)
    ukidss_hell = DoubleField(null=True)
    ukidss_hpperrbits = BigIntegerField(null=True)
    ukidss_jclass = BigIntegerField(null=True)
    ukidss_jell = DoubleField(null=True)
    ukidss_jpperrbits = BigIntegerField(null=True)
    ukidss_kclass = BigIntegerField(null=True)
    ukidss_kell = DoubleField(null=True)
    ukidss_kpperrbits = BigIntegerField(null=True)
    ukidss_mergedclass = BigIntegerField(null=True)
    ukidss_mergedclassstat = DoubleField(null=True)
    ukidss_pstar = DoubleField(null=True)
    virac2_chisq = DoubleField(null=True)
    virac2_uwe = DoubleField(null=True)
    vvvx_cueventid = BigIntegerField(null=True)
    vvvx_framesetid = BigIntegerField(null=True)
    vvvx_hmkspnt = DoubleField(null=True)
    vvvx_hmkspnterr = DoubleField(null=True)
    vvvx_htmid = BigIntegerField(null=True)
    vvvx_jmhpnt = DoubleField(null=True)
    vvvx_jmhpnterr = DoubleField(null=True)
    vvvx_jmkspnt = DoubleField(null=True)
    vvvx_jmkspnterr = DoubleField(null=True)
    vvvx_priorsec = BigIntegerField(null=True)
    glimpse_designation = TextField(null=True, index=True)
    glimpse_mag36 = FloatField(null=True)
    glimpse_mag36err = FloatField(null=True)
    glimpse_mag45 = FloatField(null=True)
    glimpse_mag45err = FloatField(null=True)
    unwise_primary_status = BigIntegerField(null=True)
    unwise_flux_w1 = FloatField(null=True)
    unwise_dflux_w1 = FloatField(null=True)
    unwise_flux_w2 = FloatField(null=True)
    unwise_dflux_w2 = FloatField(null=True)
    unwise_fracflux_w1 = FloatField(null=True)
    unwise_fracflux_w2 = FloatField(null=True)
    unwise_qf_w1 = FloatField(null=True)
    unwise_qf_w2 = FloatField(null=True)
    unwise_rchi2_w1 = FloatField(null=True)
    unwise_rchi2_w2 = FloatField(null=True)
    unwise_flags_unwise_w2 = FloatField(null=True)
    unwise_flags_info_w2 = FloatField(null=True)
    unwise_w1mag = FloatField(null=True)
    unwise_w1err = FloatField(null=True)
    unwise_w2mag = FloatField(null=True)
    unwise_w2err = FloatField(null=True)
    mircatalog = TextField(null=True)
    deepnircatalog = TextField(null=True)
    ak = DoubleField(null=True)
    ah = DoubleField(null=True)
    ejk = DoubleField(null=True)
    jk0 = DoubleField(null=True)
    h0 = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "hic_v0"


class VIRAC2(CatalogdbModel):
    sourceid = BigIntegerField(primary_key=True)
    astfit_epochs = SmallIntegerField(null=True)
    astfit_params = SmallIntegerField(null=True)
    duplicate = SmallIntegerField(null=True)
    ref_epoch = DoubleField(null=True)
    ra = DoubleField(null=True)
    ra_error = DoubleField(null=True)
    de = DoubleField(null=True)
    de_error = DoubleField(null=True)
    parallax = DoubleField(null=True)
    parallax_error = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmra_error = DoubleField(null=True)
    pmde = DoubleField(null=True)
    pmde_error = DoubleField(null=True)
    ra_de_corr = FloatField(null=True)
    ra_parallax_corr = FloatField(null=True)
    ra_pmra_corr = FloatField(null=True)
    ra_pmde_corr = FloatField(null=True)
    de_parallax_corr = FloatField(null=True)
    de_pmra_corr = FloatField(null=True)
    de_pmde_corr = FloatField(null=True)
    parallax_pmra_corr = FloatField(null=True)
    parallax_pmde_corr = FloatField(null=True)
    pmra_pmde_corr = FloatField(null=True)
    chisq = FloatField(null=True)
    uwe = FloatField(null=True)
    phot_z_mean_mag = FloatField(null=True)
    phot_z_std_mag = FloatField(null=True)
    phot_z_n_epochs = SmallIntegerField(null=True)
    z_n_obs = SmallIntegerField(null=True)
    z_n_det = SmallIntegerField(null=True)
    z_n_amb = SmallIntegerField(null=True)
    phot_y_mean_mag = FloatField(null=True)
    phot_y_std_mag = FloatField(null=True)
    phot_y_n_epochs = SmallIntegerField(null=True)
    y_n_obs = SmallIntegerField(null=True)
    y_n_det = SmallIntegerField(null=True)
    y_n_amb = SmallIntegerField(null=True)
    phot_j_mean_mag = FloatField(null=True, index=True)
    phot_j_std_mag = FloatField(null=True)
    phot_j_n_epochs = SmallIntegerField(null=True)
    j_n_obs = SmallIntegerField(null=True)
    j_n_det = SmallIntegerField(null=True)
    j_n_amb = SmallIntegerField(null=True)
    phot_h_mean_mag = FloatField(null=True, index=True)
    phot_h_std_mag = FloatField(null=True)
    phot_h_n_epochs = SmallIntegerField(null=True)
    h_n_obs = SmallIntegerField(null=True)
    h_n_det = SmallIntegerField(null=True)
    h_n_amb = SmallIntegerField(null=True)
    phot_ks_mean_mag = FloatField(null=True, index=True)
    phot_ks_std_mag = FloatField(null=True)
    phot_ks_n_epochs = SmallIntegerField(null=True)
    ks_n_obs = SmallIntegerField(null=True)
    ks_n_det = SmallIntegerField(null=True)
    ks_n_amb = SmallIntegerField(null=True)
    ks_first_epoch = DoubleField(null=True)
    ks_last_epoch = DoubleField(null=True)
    ks_skew = FloatField(null=True)
    ks_p0 = FloatField(null=True)
    ks_p1 = FloatField(null=True)
    ks_p2 = FloatField(null=True)
    ks_p4 = FloatField(null=True)
    ks_p5 = FloatField(null=True)
    ks_p8 = FloatField(null=True)
    ks_p16 = FloatField(null=True)
    ks_p25 = FloatField(null=True)
    ks_p32 = FloatField(null=True)
    ks_p50 = FloatField(null=True)
    ks_p68 = FloatField(null=True)
    ks_p75 = FloatField(null=True)
    ks_p84 = FloatField(null=True)
    ks_p92 = FloatField(null=True)
    ks_p95 = FloatField(null=True)
    ks_p96 = FloatField(null=True)
    ks_p98 = FloatField(null=True)
    ks_p99 = FloatField(null=True)
    ks_p100 = FloatField(null=True)
    ks_mad = FloatField(null=True)
    ks_med_err = FloatField(null=True)
    ks_stetson_i = DoubleField(null=True)
    ks_stetson_j = DoubleField(null=True)
    ks_stetson_k = DoubleField(null=True)
    ks_stetson_group_count = IntegerField(null=True)
    ks_eta = DoubleField(null=True)
    ks_eta_f = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "virac2"


class VVVX_PSF_DoPhot_JHKs_Source(CatalogdbModel):
    uniqueid = BigIntegerField(primary_key=True)
    cueventid = IntegerField(null=True)
    framesetid = BigIntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    cx = DoubleField(null=True)
    cy = DoubleField(null=True)
    cz = DoubleField(null=True)
    htmid = BigIntegerField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    priorsec = BigIntegerField(null=True)
    jmhpnt = FloatField(null=True)
    jmhpnterr = FloatField(null=True)
    hmkspnt = FloatField(null=True)
    hmkspnterr = FloatField(null=True)
    jmkspnt = FloatField(null=True)
    jmkspnterr = FloatField(null=True)
    jpsfmag = FloatField(null=True, index=True)
    jpsfmagerr = FloatField(null=True)
    hpsfmag = FloatField(null=True, index=True)
    hpsfmagerr = FloatField(null=True)
    kspsfmag = FloatField(null=True)
    kspsfmagerr = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "vvvx_psf_dophot_jhks_source"


class VHS(CatalogdbModel):
    sourcename = TextField(null=True)
    sourceid = BigIntegerField(primary_key=True)
    cueventid = IntegerField(null=True)
    framesetid = BigIntegerField(null=True)
    ra2000 = DoubleField(null=True)
    dec2000 = DoubleField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    lambda_ = DoubleField(column_name="lambda", null=True)
    eta = DoubleField(null=True)
    priorsec = BigIntegerField(null=True)
    ymjpnt = FloatField(null=True)
    ymjpnterr = FloatField(null=True)
    jmhpnt = FloatField(null=True)
    jmhpnterr = FloatField(null=True)
    hmkspnt = FloatField(null=True)
    hmkspnterr = FloatField(null=True)
    jmkspnt = FloatField(null=True)
    jmkspnterr = FloatField(null=True)
    ymjext = FloatField(null=True)
    ymjexterr = FloatField(null=True)
    jmhext = FloatField(null=True)
    jmhexterr = FloatField(null=True)
    hmksext = FloatField(null=True)
    hmksexterr = FloatField(null=True)
    jmksext = FloatField(null=True)
    jmksexterr = FloatField(null=True)
    mergedclassstat = FloatField(null=True)
    mergedclass = SmallIntegerField(null=True)
    pstar = FloatField(null=True)
    pgalaxy = FloatField(null=True)
    pnoise = FloatField(null=True)
    psaturated = FloatField(null=True)
    ebv = FloatField(null=True)
    ay = FloatField(null=True)
    aj = FloatField(null=True)
    ah = FloatField(null=True)
    aks = FloatField(null=True)
    ymjd = DoubleField(null=True)
    ypetromag = FloatField(null=True)
    ypetromagerr = FloatField(null=True)
    ypsfmag = FloatField(null=True)
    ypsfmagerr = FloatField(null=True)
    ysermag2d = FloatField(null=True)
    ysermag2derr = FloatField(null=True)
    yapermag3 = FloatField(null=True)
    yapermag3err = FloatField(null=True)
    yapermag4 = FloatField(null=True)
    yapermag4err = FloatField(null=True)
    yapermag6 = FloatField(null=True)
    yapermag6err = FloatField(null=True)
    yapermagnoapercorr3 = FloatField(null=True)
    yapermagnoapercorr4 = FloatField(null=True)
    yapermagnoapercorr6 = FloatField(null=True)
    yhlcorsmjradas = FloatField(null=True)
    ygausig = FloatField(null=True)
    yell = FloatField(null=True)
    ypa = FloatField(null=True)
    yerrbits = IntegerField(null=True)
    yaverageconf = FloatField(null=True)
    yclass = SmallIntegerField(null=True)
    yclassstat = FloatField(null=True)
    ypperrbits = IntegerField(null=True)
    yseqnum = IntegerField(null=True)
    yxi = FloatField(null=True)
    yeta = FloatField(null=True)
    jmjd = DoubleField(null=True)
    jpetromag = FloatField(null=True)
    jpetromagerr = FloatField(null=True)
    jpsfmag = FloatField(null=True)
    jpsfmagerr = FloatField(null=True)
    jsermag2d = FloatField(null=True)
    jsermag2derr = FloatField(null=True)
    japermag3 = FloatField(null=True)
    japermag3err = FloatField(null=True)
    japermag4 = FloatField(null=True)
    japermag4err = FloatField(null=True)
    japermag6 = FloatField(null=True)
    japermag6err = FloatField(null=True)
    japermagnoapercorr3 = FloatField(null=True)
    japermagnoapercorr4 = FloatField(null=True)
    japermagnoapercorr6 = FloatField(null=True)
    jhlcorsmjradas = FloatField(null=True)
    jgausig = FloatField(null=True)
    jell = FloatField(null=True)
    jpa = FloatField(null=True)
    jerrbits = IntegerField(null=True)
    javerageconf = FloatField(null=True)
    jclass = SmallIntegerField(null=True)
    jclassstat = FloatField(null=True)
    jpperrbits = IntegerField(null=True)
    jseqnum = IntegerField(null=True)
    jxi = FloatField(null=True)
    jeta = FloatField(null=True)
    hmjd = DoubleField(null=True)
    hpetromag = FloatField(null=True)
    hpetromagerr = FloatField(null=True)
    hpsfmag = FloatField(null=True)
    hpsfmagerr = FloatField(null=True)
    hsermag2d = FloatField(null=True)
    hsermag2derr = FloatField(null=True)
    hapermag3 = FloatField(null=True)
    hapermag3err = FloatField(null=True)
    hapermag4 = FloatField(null=True)
    hapermag4err = FloatField(null=True)
    hapermag6 = FloatField(null=True)
    hapermag6err = FloatField(null=True)
    hapermagnoapercorr3 = FloatField(null=True)
    hapermagnoapercorr4 = FloatField(null=True)
    hapermagnoapercorr6 = FloatField(null=True)
    hhlcorsmjradas = FloatField(null=True)
    hgausig = FloatField(null=True)
    hell = FloatField(null=True)
    hpa = FloatField(null=True)
    herrbits = IntegerField(null=True)
    haverageconf = FloatField(null=True)
    hclass = SmallIntegerField(null=True)
    hclassstat = FloatField(null=True)
    hpperrbits = IntegerField(null=True)
    hseqnum = IntegerField(null=True)
    hxi = FloatField(null=True)
    heta = FloatField(null=True)
    ksmjd = DoubleField(null=True)
    kspetromag = FloatField(null=True)
    kspetromagerr = FloatField(null=True)
    kspsfmag = FloatField(null=True)
    kspsfmagerr = FloatField(null=True)
    kssermag2d = FloatField(null=True)
    kssermag2derr = FloatField(null=True)
    ksapermag3 = FloatField(null=True)
    ksapermag3err = FloatField(null=True)
    ksapermag4 = FloatField(null=True)
    ksapermag4err = FloatField(null=True)
    ksapermag6 = FloatField(null=True)
    ksapermag6err = FloatField(null=True)
    ksapermagnoapercorr3 = FloatField(null=True)
    ksapermagnoapercorr4 = FloatField(null=True)
    ksapermagnoapercorr6 = FloatField(null=True)
    kshlcorsmjradas = FloatField(null=True)
    ksgausig = FloatField(null=True)
    ksell = FloatField(null=True)
    kspa = FloatField(null=True)
    kserrbits = IntegerField(null=True)
    ksaverageconf = FloatField(null=True)
    ksclass = SmallIntegerField(null=True)
    ksclassstat = FloatField(null=True)
    kspperrbits = IntegerField(null=True)
    ksseqnum = IntegerField(null=True)
    ksxi = FloatField(null=True)
    kseta = FloatField(null=True)
    primary_source = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "vhs"


class UKIDSS_DR11plus_GPS(CatalogdbModel):
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    epoch = DoubleField(null=True)
    cx = DoubleField(null=True)
    cy = DoubleField(null=True)
    cz = DoubleField(null=True)
    l = DoubleField(null=True)
    b = DoubleField(null=True)
    lambda_ = DoubleField(column_name="lambda", null=True)
    eta = DoubleField(null=True)
    elon = DoubleField(null=True)
    elat = DoubleField(null=True)
    sourceid = BigIntegerField(primary_key=True)
    framesetid = BigIntegerField(null=True)
    htmid = BigIntegerField(null=True)
    priorsec = BigIntegerField(null=True)
    sigra = DoubleField(null=True)
    sigdec = DoubleField(null=True)
    mura = DoubleField(null=True)
    mudec = DoubleField(null=True)
    sigmura = DoubleField(null=True)
    sigmudec = DoubleField(null=True)
    chi2 = DoubleField(null=True)
    jmhpnt = DoubleField(null=True)
    jmhpnterr = DoubleField(null=True)
    hmkpnt = DoubleField(null=True)
    hmkpnterr = DoubleField(null=True)
    hmk_1pnt = DoubleField(null=True)
    hmk_1pnterr = DoubleField(null=True)
    jmhext = DoubleField(null=True)
    jmhexterr = DoubleField(null=True)
    hmkext = DoubleField(null=True)
    hmkexterr = DoubleField(null=True)
    hmk_1ext = DoubleField(null=True)
    hmk_1exterr = DoubleField(null=True)
    mergedclassstat = DoubleField(null=True)
    pstar = DoubleField(null=True)
    pgalaxy = DoubleField(null=True)
    pnoise = DoubleField(null=True)
    psaturated = BigIntegerField(null=True)
    jhallmag = DoubleField(null=True)
    jhallmagerr = DoubleField(null=True)
    jpetromag = DoubleField(null=True)
    jpetromagerr = DoubleField(null=True)
    jpsfmag = DoubleField(null=True)
    jpsfmagerr = DoubleField(null=True)
    jsermag2d = DoubleField(null=True)
    jsermag2derr = DoubleField(null=True)
    japermag1 = DoubleField(null=True)
    japermag1err = DoubleField(null=True)
    japermag3 = DoubleField(null=True)
    japermag3err = DoubleField(null=True)
    japermag4 = DoubleField(null=True)
    japermag4err = DoubleField(null=True)
    jgausig = DoubleField(null=True)
    jell = DoubleField(null=True)
    jpa = DoubleField(null=True)
    jclassstat = DoubleField(null=True)
    jxi = DoubleField(null=True)
    jeta = DoubleField(null=True)
    hhallmag = DoubleField(null=True)
    hhallmagerr = DoubleField(null=True)
    hpetromag = DoubleField(null=True)
    hpetromagerr = DoubleField(null=True)
    hpsfmag = DoubleField(null=True)
    hpsfmagerr = DoubleField(null=True)
    hsermag2d = DoubleField(null=True)
    hsermag2derr = DoubleField(null=True)
    hapermag1 = DoubleField(null=True)
    hapermag1err = DoubleField(null=True)
    hapermag3 = DoubleField(null=True)
    hapermag3err = DoubleField(null=True)
    hapermag4 = DoubleField(null=True)
    hapermag4err = DoubleField(null=True)
    hgausig = DoubleField(null=True)
    hell = DoubleField(null=True)
    hpa = DoubleField(null=True)
    hclassstat = DoubleField(null=True)
    hxi = DoubleField(null=True)
    heta = DoubleField(null=True)
    khallmag = DoubleField(null=True)
    khallmagerr = DoubleField(null=True)
    kpetromag = DoubleField(null=True)
    kpetromagerr = DoubleField(null=True)
    kpsfmag = DoubleField(null=True)
    kpsfmagerr = DoubleField(null=True)
    ksermag2d = DoubleField(null=True)
    ksermag2derr = DoubleField(null=True)
    kapermag1 = DoubleField(null=True)
    kapermag1err = DoubleField(null=True)
    kapermag3 = DoubleField(null=True)
    kapermag3err = DoubleField(null=True)
    kapermag4 = DoubleField(null=True)
    kapermag4err = DoubleField(null=True)
    kgausig = DoubleField(null=True)
    kell = DoubleField(null=True)
    kpa = DoubleField(null=True)
    kclassstat = DoubleField(null=True)
    kxi = DoubleField(null=True)
    keta = DoubleField(null=True)
    k_1hallmag = DoubleField(null=True)
    k_1hallmagerr = DoubleField(null=True)
    k_1petromag = DoubleField(null=True)
    k_1petromagerr = DoubleField(null=True)
    k_1psfmag = DoubleField(null=True)
    k_1psfmagerr = DoubleField(null=True)
    k_1sermag2d = DoubleField(null=True)
    k_1sermag2derr = DoubleField(null=True)
    k_1apermag1 = DoubleField(null=True)
    k_1apermag1err = DoubleField(null=True)
    k_1apermag3 = DoubleField(null=True)
    k_1apermag3err = DoubleField(null=True)
    k_1apermag4 = DoubleField(null=True)
    k_1apermag4err = DoubleField(null=True)
    k_1gausig = DoubleField(null=True)
    k_1ell = DoubleField(null=True)
    k_1pa = DoubleField(null=True)
    k_1classstat = DoubleField(null=True)
    k_1xi = DoubleField(null=True)
    k_1eta = DoubleField(null=True)
    k_2hallmag = DoubleField(null=True)
    k_2hallmagerr = DoubleField(null=True)
    k_2petromag = DoubleField(null=True)
    k_2petromagerr = DoubleField(null=True)
    k_2psfmag = DoubleField(null=True)
    k_2psfmagerr = DoubleField(null=True)
    k_2sermag2d = DoubleField(null=True)
    k_2sermag2derr = DoubleField(null=True)
    k_2apermag1 = DoubleField(null=True)
    k_2apermag1err = DoubleField(null=True)
    k_2apermag3 = DoubleField(null=True)
    k_2apermag3err = DoubleField(null=True)
    k_2apermag4 = DoubleField(null=True)
    k_2apermag4err = DoubleField(null=True)
    k_2gausig = DoubleField(null=True)
    k_2ell = DoubleField(null=True)
    k_2pa = DoubleField(null=True)
    k_2classstat = DoubleField(null=True)
    k_2xi = DoubleField(null=True)
    k_2eta = DoubleField(null=True)
    h2hallmag = DoubleField(null=True)
    h2hallmagerr = DoubleField(null=True)
    h2petromag = DoubleField(null=True)
    h2petromagerr = DoubleField(null=True)
    h2psfmag = DoubleField(null=True)
    h2psfmagerr = DoubleField(null=True)
    h2sermag2d = DoubleField(null=True)
    h2sermag2derr = DoubleField(null=True)
    h2apermag1 = DoubleField(null=True)
    h2apermag1err = DoubleField(null=True)
    h2apermag3 = DoubleField(null=True)
    h2apermag3err = DoubleField(null=True)
    h2apermag4 = DoubleField(null=True)
    h2apermag4err = DoubleField(null=True)
    h2gausig = DoubleField(null=True)
    h2ell = DoubleField(null=True)
    h2pa = DoubleField(null=True)
    h2classstat = DoubleField(null=True)
    h2xi = DoubleField(null=True)
    h2eta = DoubleField(null=True)
    random_id = DoubleField(null=True)
    cueventid = BigIntegerField(null=True)
    jerrbits = BigIntegerField(null=True)
    jdeblend = BigIntegerField(null=True)
    jpperrbits = BigIntegerField(null=True)
    jseqnum = BigIntegerField(null=True)
    herrbits = BigIntegerField(null=True)
    hdeblend = BigIntegerField(null=True)
    hpperrbits = BigIntegerField(null=True)
    hseqnum = BigIntegerField(null=True)
    kerrbits = BigIntegerField(null=True)
    kdeblend = BigIntegerField(null=True)
    kpperrbits = BigIntegerField(null=True)
    kseqnum = BigIntegerField(null=True)
    k_1errbits = BigIntegerField(null=True)
    k_1deblend = BigIntegerField(null=True)
    k_1pperrbits = BigIntegerField(null=True)
    k_1seqnum = BigIntegerField(null=True)
    k_2errbits = BigIntegerField(null=True)
    k_2deblend = BigIntegerField(null=True)
    k_2pperrbits = BigIntegerField(null=True)
    k_2seqnum = BigIntegerField(null=True)
    h2errbits = BigIntegerField(null=True)
    h2deblend = BigIntegerField(null=True)
    h2pperrbits = BigIntegerField(null=True)
    h2seqnum = BigIntegerField(null=True)
    htm9 = BigIntegerField(null=True)
    ring256 = BigIntegerField(null=True)
    nest4096 = BigIntegerField(null=True)
    mergedclass = BigIntegerField(null=True)
    jclass = BigIntegerField(null=True)
    hclass = BigIntegerField(null=True)
    kclass = BigIntegerField(null=True)
    k_1class = BigIntegerField(null=True)
    k_2class = BigIntegerField(null=True)
    h2class = BigIntegerField(null=True)
    nframes = BigIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "ukidss_dr11plus_gps"


class AS5_ASAS_SN(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    asas_sn_id = TextField(null=True, index=True)
    ra_2000 = DoubleField(null=True)
    dec_2000 = DoubleField(null=True)
    ml_classification = TextField(null=True)
    rotating = BooleanField(null=True)
    eclipsing = BooleanField(null=True)
    pulsating = BooleanField(null=True)
    cataclysmic = BooleanField(null=True)
    misc = BooleanField(null=True)
    ml_probability = FloatField(null=True)
    mean_mag = FloatField(null=True)
    amplitude = FloatField(null=True)
    period = DoubleField(null=True)
    epochhjd = DoubleField(null=True)
    lksl_statistic = FloatField(null=True)
    parallax = FloatField(null=True)
    parallax_error = FloatField(null=True)
    pmra = FloatField(null=True)
    pmra_error = FloatField(null=True)
    pmdec = FloatField(null=True)
    pmdec_error = FloatField(null=True)
    ruwe = FloatField(null=True)
    phot_g_mean_mag = DoubleField(null=True)
    e_phot_g_mean_mag = FloatField(null=True)
    phot_bp_mean_mag = DoubleField(null=True)
    e_phot_bp_mean_mag = FloatField(null=True)
    phot_rp_mean_mag = DoubleField(null=True)
    e_phot_rp_mean_mag = FloatField(null=True)
    jmag = FloatField(null=True)
    hmag = FloatField(null=True)
    kmag = FloatField(null=True)
    e_jmag = FloatField(null=True)
    e_hmag = FloatField(null=True)
    e_kmag = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaia_dr3_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_asas_sn"


class AS5_Catalina(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    ra_2000 = DoubleField(null=True)
    dec_2000 = DoubleField(null=True)
    v_mag = FloatField(null=True)
    per = DoubleField(null=True)
    vamp = FloatField(null=True)
    cl = SmallIntegerField(null=True)
    ecl = BooleanField(null=True)
    pulse = BooleanField(null=True)
    other = BooleanField(null=True)
    class_ = TextField(column_name="class", null=True)
    rot = BooleanField(null=True)
    gmag = FloatField(null=True)
    e_gmag = FloatField(null=True)
    bpmag = FloatField(null=True)
    e_bpmag = FloatField(null=True)
    rpmag = FloatField(null=True)
    e_rpmag = FloatField(null=True)
    twomass = TextField(null=True, index=True)
    jmag = FloatField(null=True)
    hmag = FloatField(null=True)
    kmag = FloatField(null=True)
    e_jmag = FloatField(null=True)
    e_hmag = FloatField(null=True)
    e_kmag = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_catalina"


class AS5_HamStar_eRASS1(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    ero_mjd = FloatField(null=True)
    ero_pos_err = FloatField(null=True)
    ctp_id = BigIntegerField(null=True)
    ctp_sep = FloatField(null=True)
    p_coronal = DoubleField(null=True)
    p_ij = DoubleField(null=True)
    fx = DoubleField(null=True)
    train_set = BooleanField(null=True)
    coronal = BooleanField(null=True)
    ob_star = BooleanField(null=True)
    flag_opt = BooleanField(null=True)
    nway_diffctp = BooleanField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    phot_g_mean_mag = FloatField(null=True)
    phot_bp_mean_mag = FloatField(null=True)
    phot_rp_mean_mag = FloatField(null=True)
    tmass_oid = TextField(null=True)
    j_m = FloatField(null=True)
    j_msigcom = FloatField(null=True)
    h_m = FloatField(null=True)
    h_msigcom = FloatField(null=True)
    ks_m = FloatField(null=True)
    ks_msigcom = FloatField(null=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_hamstar_erass1"


class AS5_MOCA(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    moca_oid = IntegerField(null=True)
    moca_aid = TextField(null=True)
    moca_mtid = TextField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    gmag = DoubleField(null=True)
    rpmag = DoubleField(null=True)
    bpmag = DoubleField(null=True)
    parallax_mas = DoubleField(null=True)
    prot_days = DoubleField(null=True)
    twomass_id = TextField(null=True, index=True)
    j_m = FloatField(null=True)
    h_m = FloatField(null=True)
    k_m = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaiadr3_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_moca"


class AS5_TESS_EBs(CatalogdbModel):
    tic_id = IntegerField(primary_key=True)
    ra_2000 = DoubleField(null=True)
    dec_2000 = DoubleField(null=True)
    tmag = FloatField(null=True)
    per = DoubleField(null=True)
    t0_pri = DoubleField(null=True)
    t0_sec = DoubleField(null=True)
    phase = FloatField(null=True)
    twomass_designation = TextField(null=True, index=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "as5_tess_ebs"


class AS5_TESS_Rot(CatalogdbModel):
    tic_id = IntegerField(primary_key=True)
    dr2_source_id = BigIntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    parallax = DoubleField(null=True)
    pmra = DoubleField(null=True)
    pmdec = DoubleField(null=True)
    teff = FloatField(null=True)
    tmag = FloatField(null=True)
    phot_g_mean_mag = FloatField(null=True)
    phot_g_mean_mag_0 = FloatField(null=True)
    phot_bp_mean_mag = FloatField(null=True)
    phot_bp_mean_mag_0 = FloatField(null=True)
    phot_rp_mean_mag = FloatField(null=True)
    phot_rp_mean_mag_0 = FloatField(null=True)
    bpmrp0 = FloatField(null=True)
    extinction_a0 = FloatField(null=True)
    ruwe = FloatField(null=True)
    non_single_star = SmallIntegerField(null=True)
    adopted_period = FloatField(null=True)
    adopted_period_unc = FloatField(null=True)
    flag_multiple_periods = BooleanField(null=True)
    flag_possible_binary = BooleanField(null=True)
    final_n_contams = FloatField(null=True)
    flag_one_cvz_sector = BooleanField(null=True)
    flag_doubled_period = BooleanField(null=True)
    n_secs = SmallIntegerField(null=True)
    n_sec_ratio = FloatField(null=True)
    median_amplitude = DoubleField(null=True)
    sectors = TextField(null=True)
    sector_periods = TextField(null=True)
    sector_sys_scores = TextField(null=True)
    sector_sig_scores = TextField(null=True)
    sector_match_scores = TextField(null=True)
    sector_harmonic_scores = TextField(null=True)
    sector_match_probs = TextField(null=True)
    sector_harmonic_probs = TextField(null=True)
    sector_amplitudes = TextField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="dr3_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_tess_rot"


class AS5_VVV_RR_Lyr(CatalogdbModel):
    id = TextField(primary_key=True)
    kmag = FloatField(null=True)
    e_kmag = FloatField(null=True)
    jmag = FloatField(null=True)
    e_jmag = FloatField(null=True)
    fe_h = DoubleField(null=True)
    e_fe_h = FloatField(null=True)
    e_j_k = FloatField(null=True)
    e_e_j_k = FloatField(null=True)
    amp = DoubleField(null=True)
    snr = DoubleField(null=True)
    per = DoubleField(null=True)
    flag = TextField(null=True)
    raj2000 = DoubleField(null=True)
    dej2000 = DoubleField(null=True)
    plx = DoubleField(null=True)
    gmag = FloatField(null=True)
    e_gmag = FloatField(null=True)
    bpmag = FloatField(null=True)
    e_bpmag = FloatField(null=True)
    rpmag = FloatField(null=True)
    e_rpmag = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_vvv_rr_lyr"


class AS5_YSO_SDSS(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    prob = DoubleField(null=True)
    gmag = FloatField(null=True)
    e_gmag = FloatField(null=True)
    bpmag = FloatField(null=True)
    e_bpmag = FloatField(null=True)
    rpmag = FloatField(null=True)
    e_rpmag = FloatField(null=True)
    twomass = TextField(null=True, index=True)
    jmag = FloatField(null=True)
    hmag = FloatField(null=True)
    kmag = FloatField(null=True)
    e_jmag = FloatField(null=True)
    e_hmag = FloatField(null=True)
    e_kmag = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_yso_sdss"


class AS5_YSO_Spitzer(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    mag_3_6 = DoubleField(null=True)
    mag_4_5 = DoubleField(null=True)
    mag_5_8 = DoubleField(null=True)
    mag_8_0 = DoubleField(null=True)
    mag_24 = DoubleField(null=True)
    spitzer_source = TextField(null=True)
    gmag = FloatField(null=True)
    e_gmag = FloatField(null=True)
    bpmag = FloatField(null=True)
    e_bpmag = FloatField(null=True)
    rpmag = FloatField(null=True)
    e_rpmag = FloatField(null=True)
    twomass = TextField(null=True, index=True)
    jmag = FloatField(null=True)
    hmag = FloatField(null=True)
    kmag = FloatField(null=True)
    e_jmag = FloatField(null=True)
    e_hmag = FloatField(null=True)
    e_kmag = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "as5_yso_spitzer"


class BHM_Spiders_AGN_Superset(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    ero_version = TextField(null=True)
    ero_detuid = TextField(null=True)
    ero_flux = FloatField(null=True)
    ero_flux_err = FloatField(null=True)
    ero_ext = FloatField(null=True)
    ero_ext_err = FloatField(null=True)
    ero_ext_like = FloatField(null=True)
    ero_det_like = FloatField(null=True)
    ero_ra = DoubleField(null=True)
    ero_dec = DoubleField(null=True)
    ero_radec_err = FloatField(null=True)
    xmatch_method = TextField(null=True)
    xmatch_version = TextField(null=True)
    xmatch_dist = FloatField(null=True)
    xmatch_metric = FloatField(null=True)
    xmatch_flags = BigIntegerField(null=True)
    target_class = TextField(null=True)
    target_priority = IntegerField(null=True)
    target_has_spec = IntegerField(null=True)
    best_opt = TextField(null=True)
    ls_id = BigIntegerField(null=True)
    ps1_dr2_objid = BigIntegerField(null=True)
    gaia_dr2_source_id = BigIntegerField(null=True, index=True)
    des_dr1_coadd_object_id = BigIntegerField(null=True)
    sdss_dr16_objid = BigIntegerField(null=True)
    opt_ra = DoubleField(null=True)
    opt_dec = DoubleField(null=True)
    opt_pmra = FloatField(null=True)
    opt_pmdec = FloatField(null=True)
    opt_epoch = FloatField(null=True)
    opt_modelflux_g = FloatField(null=True)
    opt_modelflux_ivar_g = FloatField(null=True)
    opt_modelflux_r = FloatField(null=True)
    opt_modelflux_ivar_r = FloatField(null=True)
    opt_modelflux_i = FloatField(null=True)
    opt_modelflux_ivar_i = FloatField(null=True)
    opt_modelflux_z = FloatField(null=True)
    opt_modelflux_ivar_z = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_dr1_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "bhm_spiders_agn_superset"


class eRASSC3_Main_GDR3_Public_27jul2026(CatalogdbModel):
    iauname = TextField(null=True, index=True)
    detuid = TextField(null=True)
    skytile = TextField(null=True)
    id_src = SmallIntegerField(null=True)
    id_cluster = SmallIntegerField(null=True)
    uid = BigIntegerField(null=True)
    uid_5xmm = BigIntegerField(null=True)
    uid_csc = TextField(null=True)
    flag_csc = BigIntegerField(null=True)
    uid_2rxs = BigIntegerField(null=True)
    uid_dr1 = BigIntegerField(null=True)
    uid_hard = BigIntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    pos_err = DoubleField(null=True)
    ra_lowerr = FloatField(null=True)
    ra_uperr = FloatField(null=True)
    dec_lowerr = FloatField(null=True)
    dec_uperr = FloatField(null=True)
    radec_err = FloatField(null=True)
    ra_raw = DoubleField(null=True)
    dec_raw = DoubleField(null=True)
    lii = DoubleField(null=True)
    bii = DoubleField(null=True)
    elon = DoubleField(null=True)
    elat = DoubleField(null=True)
    ext = FloatField(null=True)
    ext_err = FloatField(null=True)
    ext_lowerr = FloatField(null=True)
    ext_uperr = FloatField(null=True)
    ext_like = FloatField(null=True)
    det_like_0 = FloatField(null=True)
    ml_cts_1 = FloatField(null=True)
    ml_cts_err_1 = FloatField(null=True)
    ml_cts_lowerr_1 = FloatField(null=True)
    ml_cts_uperr_1 = FloatField(null=True)
    ml_rate_1 = FloatField(null=True)
    ml_rate_err_1 = FloatField(null=True)
    ml_rate_lowerr_1 = FloatField(null=True)
    ml_rate_uperr_1 = FloatField(null=True)
    ml_flux_1 = FloatField(null=True)
    ml_flux_err_1 = FloatField(null=True)
    ml_flux_lowerr_1 = FloatField(null=True)
    ml_flux_uperr_1 = FloatField(null=True)
    ml_bkg_1 = FloatField(null=True)
    ml_exp_1 = FloatField(null=True)
    ml_eef_1 = FloatField(null=True)
    ape_cts_1 = SmallIntegerField(null=True)
    ape_bkg_1 = FloatField(null=True)
    ape_exp_1 = FloatField(null=True)
    ape_radius_1 = FloatField(null=True)
    ape_pois_1 = FloatField(null=True)
    flag_sp_snr = SmallIntegerField(null=True)
    flag_sp_bps = SmallIntegerField(null=True)
    flag_sp_scl = SmallIntegerField(null=True)
    flag_sp_lga = SmallIntegerField(null=True)
    flag_sp_gc_cons = SmallIntegerField(null=True)
    flag_no_radec_err = SmallIntegerField(null=True)
    flag_no_ext_err = BigIntegerField(null=True)
    flag_no_cts_err = SmallIntegerField(null=True)
    flag_opt = SmallIntegerField(null=True)
    ero_gdr3_fullid = TextField(primary_key=True)
    gdr3_ra = DoubleField(null=True)
    gdr3_dec = DoubleField(null=True)
    gdr3_xray_proba = DoubleField(null=True)
    nway_separation_gdr3_ero = FloatField(null=True)
    nway_dist_bayesfactor = FloatField(null=True)
    nway_dist_post = FloatField(null=True)
    nway_bias_gdr3_xray_proba = FloatField(null=True)
    nway_p_single = FloatField(null=True)
    nway_p_any = FloatField(null=True)
    nway_p_i = FloatField(null=True)
    nway_match_flag = SmallIntegerField(null=True)
    nway_purity6 = DoubleField(null=True)
    nway_completeness6 = DoubleField(null=True)
    nway_compur6 = DoubleField(null=True)
    nway_threshold6 = DoubleField(null=True)
    nway_purity7 = DoubleField(null=True)
    nway_completeness7 = DoubleField(null=True)
    nway_compur7 = DoubleField(null=True)
    nway_threshold7 = DoubleField(null=True)
    nway_purity8 = DoubleField(null=True)
    nway_completeness8 = DoubleField(null=True)
    nway_compur8 = DoubleField(null=True)
    nway_threshold8 = DoubleField(null=True)
    gdr3_designation = TextField(null=True)
    gdr3_ref_epoch = DoubleField(null=True)
    gdr3_ra_error = FloatField(null=True)
    gdr3_dec_error = FloatField(null=True)
    gdr3_parallax = DoubleField(null=True)
    gdr3_parallax_error = FloatField(null=True)
    gdr3_parallax_over_error = FloatField(null=True)
    gdr3_pm = FloatField(null=True)
    gdr3_pmra = DoubleField(null=True)
    gdr3_pmra_error = FloatField(null=True)
    gdr3_pmdec = DoubleField(null=True)
    gdr3_pmdec_error = FloatField(null=True)
    gdr3_ruwe = FloatField(null=True)
    gdr3_phot_g_mean_flux = DoubleField(null=True)
    gdr3_phot_g_mean_flux_error = FloatField(null=True)
    gdr3_phot_g_mean_flux_over_error = FloatField(null=True)
    gdr3_phot_g_mean_mag = FloatField(null=True)
    gdr3_phot_bp_mean_flux = DoubleField(null=True)
    gdr3_phot_bp_mean_flux_error = FloatField(null=True)
    gdr3_phot_bp_mean_flux_over_error = FloatField(null=True)
    gdr3_phot_bp_mean_mag = FloatField(null=True)
    gdr3_phot_rp_mean_flux = DoubleField(null=True)
    gdr3_phot_rp_mean_flux_error = FloatField(null=True)
    gdr3_phot_rp_mean_flux_over_error = FloatField(null=True)
    gdr3_phot_rp_mean_mag = FloatField(null=True)
    gdr3_pqso = FloatField(null=True)
    gdr3_pgal = FloatField(null=True)
    gdr3_pstar = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gdr3_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "erassc3_main_gdr3_public_27jul2026"


class eRASSC3_Main_LS10_Public_27jul2026(CatalogdbModel):
    iauname = TextField(null=True, index=True)
    id_src = SmallIntegerField(null=True)
    id_cluster = SmallIntegerField(null=True)
    detuid = TextField(null=True)
    ra_raw = DoubleField(null=True)
    dec_raw = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    ra_lowerr = FloatField(null=True)
    ra_uperr = FloatField(null=True)
    dec_lowerr = FloatField(null=True)
    dec_uperr = FloatField(null=True)
    radec_err = FloatField(null=True)
    pos_err = DoubleField(null=True)
    lii = DoubleField(null=True)
    bii = DoubleField(null=True)
    elon = DoubleField(null=True)
    elat = DoubleField(null=True)
    ext = FloatField(null=True)
    ext_err = FloatField(null=True)
    ext_lowerr = FloatField(null=True)
    ext_uperr = FloatField(null=True)
    ext_like = FloatField(null=True)
    det_like_0 = FloatField(null=True)
    ml_cts_1 = FloatField(null=True)
    ml_cts_err_1 = FloatField(null=True)
    ml_cts_lowerr_1 = FloatField(null=True)
    ml_cts_uperr_1 = FloatField(null=True)
    ml_rate_1 = FloatField(null=True)
    ml_rate_err_1 = FloatField(null=True)
    ml_rate_lowerr_1 = FloatField(null=True)
    ml_rate_uperr_1 = FloatField(null=True)
    ml_flux_1 = FloatField(null=True)
    ml_flux_err_1 = FloatField(null=True)
    ml_flux_lowerr_1 = FloatField(null=True)
    ml_flux_uperr_1 = FloatField(null=True)
    ml_bkg_1 = FloatField(null=True)
    ml_exp_1 = FloatField(null=True)
    ml_eef_1 = FloatField(null=True)
    ape_cts_1 = SmallIntegerField(null=True)
    ape_bkg_1 = FloatField(null=True)
    ape_exp_1 = FloatField(null=True)
    ape_radius_1 = FloatField(null=True)
    ape_pois_1 = FloatField(null=True)
    flag_sp_snr = BigIntegerField(null=True)
    flag_sp_bps = BigIntegerField(null=True)
    flag_sp_scl = BigIntegerField(null=True)
    flag_sp_lga = BigIntegerField(null=True)
    flag_sp_gc_cons = BigIntegerField(null=True)
    flag_no_radec_err = BigIntegerField(null=True)
    flag_no_ext_err = BigIntegerField(null=True)
    flag_no_cts_err = BigIntegerField(null=True)
    ls10_release = SmallIntegerField(null=True)
    ls10_brickid = IntegerField(null=True)
    ls10_objid = IntegerField(null=True)
    ls10_fullid = TextField(null=True)
    ero_ls10_fullid = TextField(primary_key=True)
    ls10_ra = DoubleField(null=True)
    ls10_dec = DoubleField(null=True)
    ls10_xray_proba = DoubleField(null=True)
    nway_separation_ls10_ero = FloatField(null=True)
    nway_dist_bayesfactor = FloatField(null=True)
    nway_dist_post = FloatField(null=True)
    nway_bias_ls10_xray_proba = FloatField(null=True)
    nway_p_single = FloatField(null=True)
    nway_p_any = FloatField(null=True)
    nway_p_i = FloatField(null=True)
    nway_match_flag = SmallIntegerField(null=True)
    nway_purity6 = DoubleField(null=True)
    nway_completeness6 = DoubleField(null=True)
    nway_compur6 = DoubleField(null=True)
    nway_threshold6 = DoubleField(null=True)
    nway_purity7 = DoubleField(null=True)
    nway_completeness7 = DoubleField(null=True)
    nway_compur7 = DoubleField(null=True)
    nway_threshold7 = DoubleField(null=True)
    nway_purity8 = DoubleField(null=True)
    nway_completeness8 = DoubleField(null=True)
    nway_compur8 = DoubleField(null=True)
    nway_threshold8 = DoubleField(null=True)
    ls10_type = TextField(null=True)
    ls10_ra_ivar = FloatField(null=True)
    ls10_dec_ivar = FloatField(null=True)
    ls10_dchisq = ArrayField(field_class=FloatField, null=True)
    ls10_ebv = FloatField(null=True)
    ls10_flux_g = FloatField(null=True)
    ls10_flux_r = FloatField(null=True)
    ls10_flux_i = FloatField(null=True)
    ls10_flux_z = FloatField(null=True)
    ls10_flux_w1 = FloatField(null=True)
    ls10_flux_w2 = FloatField(null=True)
    ls10_flux_w3 = FloatField(null=True)
    ls10_flux_w4 = FloatField(null=True)
    ls10_flux_ivar_g = FloatField(null=True)
    ls10_flux_ivar_r = FloatField(null=True)
    ls10_flux_ivar_i = FloatField(null=True)
    ls10_flux_ivar_z = FloatField(null=True)
    ls10_flux_ivar_w1 = FloatField(null=True)
    ls10_flux_ivar_w2 = FloatField(null=True)
    ls10_flux_ivar_w3 = FloatField(null=True)
    ls10_flux_ivar_w4 = FloatField(null=True)
    ls10_mw_transmission_g = FloatField(null=True)
    ls10_mw_transmission_r = FloatField(null=True)
    ls10_mw_transmission_i = FloatField(null=True)
    ls10_mw_transmission_z = FloatField(null=True)
    ls10_mw_transmission_w1 = FloatField(null=True)
    ls10_mw_transmission_w2 = FloatField(null=True)
    ls10_mw_transmission_w3 = FloatField(null=True)
    ls10_mw_transmission_w4 = FloatField(null=True)
    ls10_anymask_g = SmallIntegerField(null=True)
    ls10_anymask_r = SmallIntegerField(null=True)
    ls10_anymask_i = SmallIntegerField(null=True)
    ls10_anymask_z = SmallIntegerField(null=True)
    ls10_allmask_g = SmallIntegerField(null=True)
    ls10_allmask_r = SmallIntegerField(null=True)
    ls10_allmask_i = SmallIntegerField(null=True)
    ls10_allmask_z = SmallIntegerField(null=True)
    ls10_wisemask_w1 = SmallIntegerField(null=True)
    ls10_wisemask_w2 = SmallIntegerField(null=True)
    ls10_psfsize_g = FloatField(null=True)
    ls10_psfsize_r = FloatField(null=True)
    ls10_psfsize_i = FloatField(null=True)
    ls10_psfsize_z = FloatField(null=True)
    ls10_psfdepth_g = FloatField(null=True)
    ls10_psfdepth_r = FloatField(null=True)
    ls10_psfdepth_i = FloatField(null=True)
    ls10_psfdepth_z = FloatField(null=True)
    ls10_psfdepth_w1 = FloatField(null=True)
    ls10_psfdepth_w2 = FloatField(null=True)
    ls10_galdepth_g = FloatField(null=True)
    ls10_galdepth_r = FloatField(null=True)
    ls10_galdepth_i = FloatField(null=True)
    ls10_galdepth_z = FloatField(null=True)
    ls10_sersic = FloatField(null=True)
    ls10_sersic_ivar = FloatField(null=True)
    ls10_shape_r = FloatField(null=True)
    ls10_shape_r_ivar = FloatField(null=True)
    ls10_shape_e1 = FloatField(null=True)
    ls10_shape_e1_ivar = FloatField(null=True)
    ls10_shape_e2 = FloatField(null=True)
    ls10_shape_e2_ivar = FloatField(null=True)
    gdr3_ref_epoch = FloatField(null=True)
    gdr3_phot_g_mean_mag = FloatField(null=True)
    gdr3_phot_g_mean_flux_over_error = FloatField(null=True)
    gdr3_phot_bp_mean_mag = FloatField(null=True)
    gdr3_phot_bp_mean_flux_over_error = FloatField(null=True)
    gdr3_phot_rp_mean_mag = FloatField(null=True)
    gdr3_phot_rp_mean_flux_over_error = FloatField(null=True)
    gdr3_pmra = FloatField(null=True)
    gdr3_pmdec = FloatField(null=True)
    gdr3_parallax = FloatField(null=True)
    gdr3_pmra_ivar = FloatField(null=True)
    gdr3_pmdec_ivar = FloatField(null=True)
    gdr3_parallax_ivar = FloatField(null=True)
    gdr3_pm_snr = DoubleField(null=True)
    gdr3_parallax_snr = DoubleField(null=True)
    dered_mag_r = DoubleField(null=True)
    dered_mag_g = DoubleField(null=True)
    dered_mag_z = DoubleField(null=True)
    dered_mag_w1 = DoubleField(null=True)
    dered_mag_w2 = DoubleField(null=True)
    softflux = DoubleField(null=True)
    salvato18_w1_x_linedistance = DoubleField(null=True)
    salvato22_zw1gr_linedistance = DoubleField(null=True)
    g_minus_r = DoubleField(null=True)
    z_minus_w1 = DoubleField(null=True)
    w1_minus_w2 = DoubleField(null=True)
    has_salvato18_agn_colors = BooleanField(null=True)
    has_salvato22_agn_colors = BooleanField(null=True)
    gdr3_moving_5sigma = BooleanField(null=True)
    main_id_simbad = TextField(null=True)
    ra_simbad = DoubleField(null=True)
    dec_simbad = DoubleField(null=True)
    simbad_known_galactic = BooleanField(null=True)
    redshift_simbad = DoubleField(null=True)
    redshift_err_simbad = DoubleField(null=True)
    morph_type_simbad = TextField(null=True)
    angdist_simbad = DoubleField(null=True)
    is_blazar_in_simbad = BooleanField(null=True)
    id_bzcat = SmallIntegerField(null=True)
    source_classification_bzcat = TextField(null=True)
    raj2000_bzcat = TextField(null=True)
    decj2000_bzcat = TextField(null=True)
    class_starex = IntegerField(null=True)
    exgal_prob_gaia_starex = DoubleField(null=True)
    exgal_prob_nogaia_starex = DoubleField(null=True)
    exgal_prob_starex = DoubleField(null=True)
    class_gal_exgal = IntegerField(null=True)
    class_jetted = SmallIntegerField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "erassc3_main_ls10_public_27jul2026"


class SDSS5_Skies_v2(CatalogdbModel):
    pix_32768 = BigIntegerField(primary_key=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    down_pix = BigIntegerField(null=True)
    tile_32 = BigIntegerField(null=True, index=True)
    valid_gaia = BooleanField(null=True)
    selected_gaia = BooleanField(null=True)
    sep_neighbour_gaia = FloatField(null=True)
    mag_neighbour_gaia = FloatField(null=True)
    valid_ls8 = BooleanField(null=True)
    selected_ls8 = BooleanField(null=True)
    sep_neighbour_ls8 = FloatField(null=True)
    mag_neighbour_ls8 = FloatField(null=True)
    valid_ps1dr2 = BooleanField(null=True)
    selected_ps1dr2 = BooleanField(null=True)
    sep_neighbour_ps1dr2 = FloatField(null=True)
    mag_neighbour_ps1dr2 = FloatField(null=True)
    valid_tmass = BooleanField(null=True)
    selected_tmass = BooleanField(null=True)
    sep_neighbour_tmass = FloatField(null=True)
    mag_neighbour_tmass = FloatField(null=True)
    valid_tycho2 = BooleanField(null=True)
    selected_tycho2 = BooleanField(null=True)
    sep_neighbour_tycho2 = FloatField(null=True)
    mag_neighbour_tycho2 = FloatField(null=True)
    valid_tmass_xsc = BooleanField(null=True)
    selected_tmass_xsc = BooleanField(null=True)
    sep_neighbour_tmass_xsc = FloatField(null=True)
    valid_virac2 = BooleanField(null=True)
    selected_virac2 = BooleanField(null=True)
    sep_neighbour_virac2 = FloatField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "sdss5_skies_v2"


class SDSS_DR16_QSO(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    sdss_name = TextField(null=True, index=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    plate = IntegerField(null=True)
    mjd = IntegerField(null=True)
    fiberid = SmallIntegerField(null=True)
    autoclass_pqn = TextField(null=True)
    autoclass_dr14q = TextField(null=True)
    is_qso_qn = SmallIntegerField(null=True)
    z_qn = DoubleField(null=True)
    random_select = SmallIntegerField(null=True)
    z_10k = DoubleField(null=True)
    z_conf_10k = SmallIntegerField(null=True)
    pipe_corr_10k = SmallIntegerField(null=True)
    is_qso_10k = SmallIntegerField(null=True)
    thing_id = BigIntegerField(null=True)
    z_vi = DoubleField(null=True)
    z_conf = SmallIntegerField(null=True)
    class_person = SmallIntegerField(null=True)
    z_dr12q = DoubleField(null=True)
    is_qso_dr12q = SmallIntegerField(null=True)
    z_dr7q_sch = DoubleField(null=True)
    is_qso_dr7q = SmallIntegerField(null=True)
    z_dr6q_hw = DoubleField(null=True)
    z_dr7q_hw = DoubleField(null=True)
    is_qso_final = SmallIntegerField(null=True)
    z = DoubleField(null=True)
    source_z = TextField(null=True)
    z_pipe = DoubleField(null=True)
    zwarning = IntegerField(null=True)
    objid = TextField(null=True)
    z_pca = DoubleField(null=True)
    zwarn_pca = BigIntegerField(null=True)
    deltachi2_pca = DoubleField(null=True)
    z_halpha = DoubleField(null=True)
    zwarn_halpha = BigIntegerField(null=True)
    deltachi2_halpha = DoubleField(null=True)
    z_hbeta = DoubleField(null=True)
    zwarn_hbeta = BigIntegerField(null=True)
    deltachi2_hbeta = DoubleField(null=True)
    z_mgii = DoubleField(null=True)
    zwarn_mgii = BigIntegerField(null=True)
    deltachi2_mgii = DoubleField(null=True)
    z_ciii = DoubleField(null=True)
    zwarn_ciii = BigIntegerField(null=True)
    deltachi2_ciii = DoubleField(null=True)
    z_civ = DoubleField(null=True)
    zwarn_civ = BigIntegerField(null=True)
    deltachi2_civ = DoubleField(null=True)
    z_lya = DoubleField(null=True)
    zwarn_lya = BigIntegerField(null=True)
    deltachi2_lya = DoubleField(null=True)
    z_lyawg = FloatField(null=True)
    z_dla = ArrayField(field_class=DoubleField, null=True)
    nhi_dla = ArrayField(field_class=DoubleField, null=True)
    conf_dla = ArrayField(field_class=DoubleField, null=True)
    bal_prob = FloatField(null=True)
    bi_civ = DoubleField(null=True)
    err_bi_civ = DoubleField(null=True)
    ai_civ = DoubleField(null=True)
    err_ai_civ = DoubleField(null=True)
    bi_siiv = DoubleField(null=True)
    err_bi_siiv = DoubleField(null=True)
    ai_siiv = DoubleField(null=True)
    err_ai_siiv = DoubleField(null=True)
    boss_target1 = BigIntegerField(null=True)
    eboss_target0 = BigIntegerField(null=True)
    eboss_target1 = BigIntegerField(null=True)
    eboss_target2 = BigIntegerField(null=True)
    ancillary_target1 = BigIntegerField(null=True)
    ancillary_target2 = BigIntegerField(null=True)
    nspec_sdss = IntegerField(null=True)
    nspec_boss = IntegerField(null=True)
    nspec = IntegerField(null=True)
    plate_duplicate = ArrayField(field_class=IntegerField, null=True)
    mjd_duplicate = ArrayField(field_class=IntegerField, null=True)
    fiberid_duplicate = ArrayField(field_class=SmallIntegerField, null=True)
    spectro_duplicate = ArrayField(field_class=SmallIntegerField, null=True)
    skyversion = SmallIntegerField(null=True)
    run_number = IntegerField(null=True)
    rerun_number = TextField(null=True)
    camcol_number = IntegerField(null=True)
    field_number = IntegerField(null=True)
    id_number = IntegerField(null=True)
    lambda_eff = DoubleField(null=True)
    zoffset = DoubleField(null=True)
    xfocal = DoubleField(null=True)
    yfocal = DoubleField(null=True)
    chunk = TextField(null=True)
    tile = IntegerField(null=True)
    platesn2 = DoubleField(null=True)
    psfflux = ArrayField(field_class=FloatField, null=True)
    psfflux_ivar = ArrayField(field_class=DoubleField, null=True)
    psfmag = ArrayField(field_class=FloatField, null=True)
    psfmagerr = ArrayField(field_class=DoubleField, null=True)
    extinction = ArrayField(field_class=FloatField, null=True)
    m_i = DoubleField(null=True)
    sn_median_all = DoubleField(null=True)
    galex_matched = SmallIntegerField(null=True)
    fuv = DoubleField(null=True)
    fuv_ivar = DoubleField(null=True)
    nuv = DoubleField(null=True)
    nuv_ivar = DoubleField(null=True)
    ukidss_matched = SmallIntegerField(null=True)
    yflux = DoubleField(null=True)
    yflux_err = DoubleField(null=True)
    jflux = DoubleField(null=True)
    jflux_err = DoubleField(null=True)
    hflux = DoubleField(null=True)
    hflux_err = DoubleField(null=True)
    kflux = DoubleField(null=True)
    kflux_err = DoubleField(null=True)
    w1_flux = FloatField(null=True)
    w1_flux_ivar = FloatField(null=True)
    w1_mag = FloatField(null=True)
    w1_mag_err = FloatField(null=True)
    w1_chi2 = FloatField(null=True)
    w1_flux_snr = FloatField(null=True)
    w1_src_frac = FloatField(null=True)
    w1_ext_flux = FloatField(null=True)
    w1_ext_frac = FloatField(null=True)
    w1_npix = SmallIntegerField(null=True)
    w2_flux = FloatField(null=True)
    w2_flux_ivar = FloatField(null=True)
    w2_mag = FloatField(null=True)
    w2_mag_err = FloatField(null=True)
    w2_chi2 = FloatField(null=True)
    w2_flux_snr = FloatField(null=True)
    w2_src_frac = FloatField(null=True)
    w2_ext_flux = FloatField(null=True)
    w2_ext_frac = FloatField(null=True)
    w2_npix = SmallIntegerField(null=True)
    first_matched = SmallIntegerField(null=True)
    first_flux = DoubleField(null=True)
    first_snr = DoubleField(null=True)
    sdss2first_sep = DoubleField(null=True)
    jmag = DoubleField(null=True)
    jmag_err = DoubleField(null=True)
    jsnr = DoubleField(null=True)
    jrdflag = IntegerField(null=True)
    hmag = DoubleField(null=True)
    hmag_err = DoubleField(null=True)
    hsnr = DoubleField(null=True)
    hrdflag = IntegerField(null=True)
    kmag = DoubleField(null=True)
    kmag_err = DoubleField(null=True)
    ksnr = DoubleField(null=True)
    krdflag = IntegerField(null=True)
    sdss2mass_sep = DoubleField(null=True)
    tworxs_id = TextField(null=True)
    tworxs_ra = DoubleField(null=True)
    tworxs_dec = DoubleField(null=True)
    tworxs_src_flux = FloatField(null=True)
    tworxs_src_flux_err = FloatField(null=True)
    sdss2rosat_sep = DoubleField(null=True)
    xmm_src_id = BigIntegerField(null=True)
    xmm_ra = DoubleField(null=True)
    xmm_dec = DoubleField(null=True)
    xmm_soft_flux = FloatField(null=True)
    xmm_soft_flux_err = FloatField(null=True)
    xmm_hard_flux = FloatField(null=True)
    xmm_hard_flux_err = FloatField(null=True)
    xmm_total_flux = FloatField(null=True)
    xmm_total_flux_err = FloatField(null=True)
    xmm_total_lum = FloatField(null=True)
    sdss2xmm_sep = DoubleField(null=True)
    gaia_matched = SmallIntegerField(null=True)
    gaia_designation = TextField(null=True)
    gaia_ra = DoubleField(null=True)
    gaia_dec = DoubleField(null=True)
    gaia_parallax = DoubleField(null=True)
    gaia_parallax_err = DoubleField(null=True)
    gaia_pm_ra = DoubleField(null=True)
    gaia_pm_ra_err = DoubleField(null=True)
    gaia_pm_dec = DoubleField(null=True)
    gaia_pm_dec_err = DoubleField(null=True)
    gaia_g_mag = DoubleField(null=True)
    gaia_g_flux_snr = DoubleField(null=True)
    gaia_bp_mag = DoubleField(null=True)
    gaia_bp_flux_snr = DoubleField(null=True)
    gaia_rp_mag = DoubleField(null=True)
    gaia_rp_flux_snr = DoubleField(null=True)
    sdss2gaia_sep = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "sdss_dr16_qso"


class SDSS_DR16_QSO_Superset_v3(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    sdss_name = TextField(null=True, index=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    plate = IntegerField(null=True)
    mjd = IntegerField(null=True)
    fiberid = SmallIntegerField(null=True)
    autoclass_pqn = TextField(null=True)
    autoclass_dr14q = TextField(null=True)
    is_qso_qn = SmallIntegerField(null=True)
    z_qn = DoubleField(null=True)
    random_select = SmallIntegerField(null=True)
    z_10k = DoubleField(null=True)
    z_conf_10k = SmallIntegerField(null=True)
    pipe_corr_10k = SmallIntegerField(null=True)
    is_qso_10k = SmallIntegerField(null=True)
    prim_rec = SmallIntegerField(null=True)
    thing_id = BigIntegerField(null=True)
    z_vi = DoubleField(null=True)
    z_conf = SmallIntegerField(null=True)
    class_person = SmallIntegerField(null=True)
    z_dr12q = DoubleField(null=True)
    is_qso_dr12q = SmallIntegerField(null=True)
    z_dr7q_sch = DoubleField(null=True)
    is_qso_dr7q = SmallIntegerField(null=True)
    z_dr6q_hw = DoubleField(null=True)
    z_dr7q_hw = DoubleField(null=True)
    is_qso_final = SmallIntegerField(null=True)
    z = DoubleField(null=True)
    source_z = TextField(null=True)
    z_pipe = DoubleField(null=True)
    zwarning = IntegerField(null=True)
    objid = TextField(null=True)
    z_pca = DoubleField(null=True)
    zwarn_pca = BigIntegerField(null=True)
    deltachi2_pca = DoubleField(null=True)
    z_halpha = DoubleField(null=True)
    zwarn_halpha = BigIntegerField(null=True)
    deltachi2_halpha = DoubleField(null=True)
    z_hbeta = DoubleField(null=True)
    zwarn_hbeta = BigIntegerField(null=True)
    deltachi2_hbeta = DoubleField(null=True)
    z_mgii = DoubleField(null=True)
    zwarn_mgii = BigIntegerField(null=True)
    deltachi2_mgii = DoubleField(null=True)
    z_ciii = DoubleField(null=True)
    zwarn_ciii = BigIntegerField(null=True)
    deltachi2_ciii = DoubleField(null=True)
    z_civ = DoubleField(null=True)
    zwarn_civ = BigIntegerField(null=True)
    deltachi2_civ = DoubleField(null=True)
    z_lya = DoubleField(null=True)
    zwarn_lya = BigIntegerField(null=True)
    deltachi2_lya = DoubleField(null=True)
    z_dla = ArrayField(field_class=DoubleField, null=True)
    nhi_dla = ArrayField(field_class=DoubleField, null=True)
    conf_dla = ArrayField(field_class=DoubleField, null=True)
    bal_prob = FloatField(null=True)
    bi_civ = DoubleField(null=True)
    err_bi_civ = DoubleField(null=True)
    ai_civ = DoubleField(null=True)
    err_ai_civ = DoubleField(null=True)
    bi_siiv = DoubleField(null=True)
    err_bi_siiv = DoubleField(null=True)
    ai_siiv = DoubleField(null=True)
    err_ai_siiv = DoubleField(null=True)
    boss_target1 = BigIntegerField(null=True)
    eboss_target0 = BigIntegerField(null=True)
    eboss_target1 = BigIntegerField(null=True)
    eboss_target2 = BigIntegerField(null=True)
    ancillary_target1 = BigIntegerField(null=True)
    ancillary_target2 = BigIntegerField(null=True)
    nspec_sdss = IntegerField(null=True)
    nspec_boss = IntegerField(null=True)
    nspec = IntegerField(null=True)
    plate_duplicate = ArrayField(field_class=IntegerField, null=True)
    mjd_duplicate = ArrayField(field_class=IntegerField, null=True)
    fiberid_duplicate = ArrayField(field_class=SmallIntegerField, null=True)
    spectro_duplicate = ArrayField(field_class=SmallIntegerField, null=True)
    skyversion = SmallIntegerField(null=True)
    run_number = IntegerField(null=True)
    rerun_number = TextField(null=True)
    camcol_number = IntegerField(null=True)
    field_number = IntegerField(null=True)
    id_number = IntegerField(null=True)
    lambda_eff = DoubleField(null=True)
    zoffset = DoubleField(null=True)
    xfocal = DoubleField(null=True)
    yfocal = DoubleField(null=True)
    chunk = TextField(null=True)
    tile = IntegerField(null=True)
    platesn2 = DoubleField(null=True)
    psfflux = ArrayField(field_class=FloatField, null=True)
    psfflux_ivar = ArrayField(field_class=DoubleField, null=True)
    psfmag = ArrayField(field_class=FloatField, null=True)
    psfmagerr = ArrayField(field_class=DoubleField, null=True)
    extinction = ArrayField(field_class=FloatField, null=True)
    sn_median_all = DoubleField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    class Meta:
        table_name = "sdss_dr16_qso_superset_v3"


class SDSS_DR17_APOGEE_Allstarmerge(CatalogdbModel):
    apogee_id = TextField(primary_key=True)
    nvisits = SmallIntegerField(null=True)
    nentries = IntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    glon = DoubleField(null=True)
    glat = DoubleField(null=True)
    pmra = FloatField(null=True)
    pmdec = FloatField(null=True)
    pm_src = TextField(null=True)
    j = FloatField(null=True)
    j_err = FloatField(null=True)
    h = FloatField(null=True)
    h_err = FloatField(null=True)
    k = FloatField(null=True)
    k_err = FloatField(null=True)
    ak = FloatField(null=True)
    vhelio_avg = FloatField(null=True)
    vhelio_err = FloatField(null=True)
    vscatter = FloatField(null=True)
    sig_rvvar = FloatField(null=True)
    baseline = FloatField(null=True)
    mean_fiber = FloatField(null=True)
    sig_fiber = FloatField(null=True)
    stars_pk = TextField(null=True)
    nvisits_entry = TextField(null=True)
    snr_entry = TextField(null=True)
    telescopes = TextField(null=True)
    fields = TextField(null=True)
    targflags = TextField(null=True)
    starflags = TextField(null=True)
    aspcapflags = TextField(null=True)
    member = TextField(null=True)
    dist = FloatField(null=True)
    dist_err = FloatField(null=True)
    dist_src = TextField(null=True)
    teff_avg = FloatField(null=True)
    teff_avg_err = FloatField(null=True)
    logg_avg = FloatField(null=True)
    logg_avg_err = FloatField(null=True)
    m_h_avg = FloatField(null=True)
    m_h_avg_err = FloatField(null=True)
    visits_pk = TextField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaia_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "sdss_dr17_apogee_allstarmerge"


class SDSS_DR20_QSO_Prop_v6_2_1(CatalogdbModel):
    id = BigIntegerField(primary_key=True)
    obs = TextField(null=True)
    mjd = IntegerField(null=True)
    catalogid_v1 = BigIntegerField(null=True, index=True)
    objid = TextField(null=True)
    z_pip = DoubleField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    z_fit = DoubleField(null=True)
    z_sys = DoubleField(null=True)
    z_sys_err = DoubleField(null=True)
    has_vi = DoubleField(null=True)
    z_vi = DoubleField(null=True)
    sn_ratio_conti = DoubleField(null=True)
    ebv = DoubleField(null=True)
    conti_para = ArrayField(field_class=DoubleField, null=True)
    conti_para_err = ArrayField(field_class=DoubleField, null=True)
    fe_uv_opt_para = ArrayField(field_class=DoubleField, null=True)
    fe_uv_opt_para_err = ArrayField(field_class=DoubleField, null=True)
    logl1350 = DoubleField(null=True)
    logl1350_err = DoubleField(null=True)
    logl1700 = DoubleField(null=True)
    logl1700_err = DoubleField(null=True)
    logl2500 = DoubleField(null=True)
    logl2500_err = DoubleField(null=True)
    logl3000 = DoubleField(null=True)
    logl3000_err = DoubleField(null=True)
    logl4200 = DoubleField(null=True)
    logl4200_err = DoubleField(null=True)
    logl5100 = DoubleField(null=True)
    logl5100_err = DoubleField(null=True)
    conti_npix = DoubleField(null=True)
    frac_host_4200 = DoubleField(null=True)
    frac_host_5100 = DoubleField(null=True)
    dn4000 = DoubleField(null=True)
    host_decomp_para = ArrayField(field_class=DoubleField, null=True)
    halpha = ArrayField(field_class=DoubleField, null=True)
    halpha_err = ArrayField(field_class=DoubleField, null=True)
    halpha_br = ArrayField(field_class=DoubleField, null=True)
    halpha_br_err = ArrayField(field_class=DoubleField, null=True)
    halpha_na = ArrayField(field_class=DoubleField, null=True)
    halpha_na_err = ArrayField(field_class=DoubleField, null=True)
    nii6549 = ArrayField(field_class=DoubleField, null=True)
    nii6549_err = ArrayField(field_class=DoubleField, null=True)
    nii6585 = ArrayField(field_class=DoubleField, null=True)
    nii6585_err = ArrayField(field_class=DoubleField, null=True)
    sii6718 = ArrayField(field_class=DoubleField, null=True)
    sii6718_err = ArrayField(field_class=DoubleField, null=True)
    sii6732 = ArrayField(field_class=DoubleField, null=True)
    sii6732_err = ArrayField(field_class=DoubleField, null=True)
    hbeta = ArrayField(field_class=DoubleField, null=True)
    hbeta_err = ArrayField(field_class=DoubleField, null=True)
    hbeta_br = ArrayField(field_class=DoubleField, null=True)
    hbeta_br_err = ArrayField(field_class=DoubleField, null=True)
    heii4687 = ArrayField(field_class=DoubleField, null=True)
    heii4687_err = ArrayField(field_class=DoubleField, null=True)
    heii4687_br = ArrayField(field_class=DoubleField, null=True)
    heii4687_br_err = ArrayField(field_class=DoubleField, null=True)
    oiii5007 = ArrayField(field_class=DoubleField, null=True)
    oiii5007_err = ArrayField(field_class=DoubleField, null=True)
    oiii5007c = ArrayField(field_class=DoubleField, null=True)
    oiii5007c_err = ArrayField(field_class=DoubleField, null=True)
    oiii4960 = ArrayField(field_class=DoubleField, null=True)
    oiii4960_err = ArrayField(field_class=DoubleField, null=True)
    oiii4960c = ArrayField(field_class=DoubleField, null=True)
    oiii4960c_err = ArrayField(field_class=DoubleField, null=True)
    hgamma = ArrayField(field_class=DoubleField, null=True)
    hgamma_err = ArrayField(field_class=DoubleField, null=True)
    hdelta = ArrayField(field_class=DoubleField, null=True)
    hdelta_err = ArrayField(field_class=DoubleField, null=True)
    caii3934 = ArrayField(field_class=DoubleField, null=True)
    caii3934_err = ArrayField(field_class=DoubleField, null=True)
    oii3728 = ArrayField(field_class=DoubleField, null=True)
    oii3728_err = ArrayField(field_class=DoubleField, null=True)
    nev3426 = ArrayField(field_class=DoubleField, null=True)
    nev3426_err = ArrayField(field_class=DoubleField, null=True)
    mgii = ArrayField(field_class=DoubleField, null=True)
    mgii_err = ArrayField(field_class=DoubleField, null=True)
    mgii_br = ArrayField(field_class=DoubleField, null=True)
    mgii_br_err = ArrayField(field_class=DoubleField, null=True)
    ciii_br = ArrayField(field_class=DoubleField, null=True)
    ciii_br_err = ArrayField(field_class=DoubleField, null=True)
    siiii1892 = ArrayField(field_class=DoubleField, null=True)
    siiii1892_err = ArrayField(field_class=DoubleField, null=True)
    aliii1857 = ArrayField(field_class=DoubleField, null=True)
    aliii1857_err = ArrayField(field_class=DoubleField, null=True)
    niii1750 = ArrayField(field_class=DoubleField, null=True)
    niii1750_err = ArrayField(field_class=DoubleField, null=True)
    civ = ArrayField(field_class=DoubleField, null=True)
    civ_err = ArrayField(field_class=DoubleField, null=True)
    heii1640 = ArrayField(field_class=DoubleField, null=True)
    heii1640_err = ArrayField(field_class=DoubleField, null=True)
    heii1640_br = ArrayField(field_class=DoubleField, null=True)
    heii1640_br_err = ArrayField(field_class=DoubleField, null=True)
    siiv_oiv = ArrayField(field_class=DoubleField, null=True)
    siiv_oiv_err = ArrayField(field_class=DoubleField, null=True)
    oi1304 = ArrayField(field_class=DoubleField, null=True)
    oi1304_err = ArrayField(field_class=DoubleField, null=True)
    lya = ArrayField(field_class=DoubleField, null=True)
    lya_err = ArrayField(field_class=DoubleField, null=True)
    nv1240 = ArrayField(field_class=DoubleField, null=True)
    nv1240_err = ArrayField(field_class=DoubleField, null=True)
    ha_stat = ArrayField(field_class=DoubleField, null=True)
    hb_stat = ArrayField(field_class=DoubleField, null=True)
    hghd_stat = ArrayField(field_class=DoubleField, null=True)
    mgii_stat = ArrayField(field_class=DoubleField, null=True)
    ciii_stat = ArrayField(field_class=DoubleField, null=True)
    civ_stat = ArrayField(field_class=DoubleField, null=True)
    siiv_stat = ArrayField(field_class=DoubleField, null=True)
    lya_stat = ArrayField(field_class=DoubleField, null=True)
    caii_stat = ArrayField(field_class=DoubleField, null=True)
    oii_stat = ArrayField(field_class=DoubleField, null=True)
    nev_stat = ArrayField(field_class=DoubleField, null=True)
    loglbol = DoubleField(null=True)
    loglbol_err = DoubleField(null=True)
    logmbh_hb = DoubleField(null=True)
    logmbh_hb_err = DoubleField(null=True)
    logmbh_mgii = DoubleField(null=True)
    logmbh_mgii_err = DoubleField(null=True)
    logmbh_civ = DoubleField(null=True)
    logmbh_civ_err = DoubleField(null=True)
    logmbh = DoubleField(null=True)
    logmbh_err = DoubleField(null=True)
    loglledd_ratio = DoubleField(null=True)
    loglledd_ratio_err = DoubleField(null=True)
    sdss_id = BigIntegerField(null=True, index=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaia_dr3_source_id",
        backref="+",
        index=True,
        null=True,
    )
    twomass_psc = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="twomass_pts_key",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "sdss_dr20_qso_prop_v6_2_1"


class SDSS_ID_To_Catalog(CatalogdbModel):
    pk = BigIntegerField(primary_key=True)
    sdss_id = BigIntegerField(null=True, index=True)
    catalogid = BigIntegerField(null=True, index=True)
    version_id = IntegerField(null=True)
    lead = TextField(null=True)
    allstar_dr17_synspec_rev1__apstar_id = TextField(null=True)
    bhm_rm_v0__pk = BigIntegerField(null=True)
    bhm_rm_v0_2__pk = BigIntegerField(null=True)
    catwise__source_id = TextField(null=True)
    catwise2020__source_id = TextField(null=True)
    gaia_dr2_source__source_id = BigIntegerField(null=True)
    guvcat__objid = BigIntegerField(null=True)
    legacy_survey_dr10__ls_id = BigIntegerField(null=True)
    legacy_survey_dr8__ls_id = BigIntegerField(null=True)
    mangatarget__mangaid = TextField(null=True)
    marvels_dr11_star__starname = TextField(null=True)
    marvels_dr12_star__pk = BigIntegerField(null=True)
    mastar_goodstars__mangaid = TextField(null=True)
    panstarrs1__catid_objid = BigIntegerField(null=True)
    ps1_g18__objid = BigIntegerField(null=True)
    sdss_dr13_photoobj__objid = BigIntegerField(null=True)
    sdss_dr17_specobj__specobjid = BigIntegerField(null=True)
    sdss_dr19p_speclite__pk = BigIntegerField(null=True)
    skymapper_dr1_1__object_id = BigIntegerField(null=True)
    skymapper_dr2__object_id = BigIntegerField(null=True)
    supercosmos__objid = BigIntegerField(null=True)
    tic_v8__id = BigIntegerField(null=True)

    allwise = ForeignKeyField(
        AllWise,
        field="cntr",
        column_name="allwise__cntr",
        backref="+",
        null=True,
    )
    apoglimpse = ForeignKeyField(
        APOGLIMPSE,
        field="designation",
        column_name="apoglimpse__designation",
        backref="+",
        null=True,
    )
    deep_glimpse = ForeignKeyField(
        DeepGLIMPSE,
        field="designation",
        column_name="deep_glimpse__designation",
        backref="+",
        null=True,
    )
    gaia_dr3_source = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaia_dr3_source__source_id",
        backref="+",
        null=True,
    )
    glimpse = ForeignKeyField(
        GLIMPSE,
        field="glimpse_id",
        column_name="glimpse__pk",
        backref="+",
        null=True,
    )
    glimpse_proper = ForeignKeyField(
        GLIMPSE_Proper,
        field="designation",
        column_name="glimpse_proper__designation",
        backref="+",
        null=True,
    )
    twomass_psc = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="twomass_psc__pts_key",
        backref="+",
        null=True,
    )
    tycho2 = ForeignKeyField(
        Tycho2,
        field="designation",
        column_name="tycho2__designation",
        backref="+",
        null=True,
    )
    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise__unwise_objid",
        backref="+",
        null=True,
    )
    virac2 = ForeignKeyField(
        VIRAC2,
        field="sourceid",
        column_name="virac2__sourceid",
        backref="+",
        null=True,
    )

    class Meta:
        table_name = "sdss_id_to_catalog"


class DueRhythmSuperset(CatalogdbModel):
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    sdss_id = BigIntegerField(null=True, index=True)
    catalogid_v1 = BigIntegerField(primary_key=True)
    type = TextField(null=True)
    epoch = FloatField(null=True)
    mag_g = FloatField(null=True)
    mag_r = FloatField(null=True)
    mag_i = FloatField(null=True)
    mag_z = FloatField(null=True)
    mag_gaia_bp = FloatField(null=True)
    mag_gaia_g = FloatField(null=True)
    mag_gaia_rp = FloatField(null=True)
    mag_j = FloatField(null=True)
    mag_h = FloatField(null=True)
    mag_k = FloatField(null=True)
    optical_prov = TextField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    gaia_dr3 = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="gaia_dr3_source_id",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "due_rhythm_superset"


class HIC_v1(CatalogdbModel):
    hge_id = BigIntegerField(primary_key=True)
    healpix_8 = BigIntegerField(null=True, index=True)
    origin = TextField(null=True)
    link_class = TextField(null=True)
    tmass_id = TextField(null=True, index=True)
    detected_by = TextField(null=True)
    virac2_id = BigIntegerField(null=True)
    vvvx_id = BigIntegerField(null=True)
    gps_id = BigIntegerField(null=True)
    vhs_id = BigIntegerField(null=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    epoch = DoubleField(null=True)
    pos_src = TextField(null=True)
    j = DoubleField(null=True)
    h = DoubleField(null=True, index=True)
    ks = DoubleField(null=True)
    ej = DoubleField(null=True)
    eh = DoubleField(null=True)
    eks = DoubleField(null=True)
    phot_src = TextField(null=True)
    tm_j = DoubleField(null=True)
    tm_h = DoubleField(null=True)
    tm_ks = DoubleField(null=True)
    n_components = BigIntegerField(null=True)
    companion_frac = DoubleField(null=True)
    inside_2mass_psf = BooleanField(null=True)
    in_halo = BooleanField(null=True)
    flag_shadowed = BooleanField(null=True)
    flag_halo = BooleanField(null=True)
    flag_suspicious = BooleanField(null=True)
    virac2_uwe = DoubleField(null=True)
    virac2_h_n_det = SmallIntegerField(null=True)
    virac2_h_n_obs = SmallIntegerField(null=True)
    tmass_ph_qual = TextField(null=True)
    tmass_cc_flg = TextField(null=True)
    tmass_rd_flg = TextField(null=True)
    glimpse_designation = TextField(null=True, index=True)
    glimpse_mag36 = FloatField(null=True)
    glimpse_mag36err = FloatField(null=True)
    glimpse_mag45 = FloatField(null=True)
    glimpse_mag45err = FloatField(null=True)
    unwise_primary_status = BigIntegerField(null=True)
    unwise_flux_w1 = FloatField(null=True)
    unwise_dflux_w1 = FloatField(null=True)
    unwise_flux_w2 = FloatField(null=True)
    unwise_dflux_w2 = FloatField(null=True)
    unwise_fracflux_w1 = FloatField(null=True)
    unwise_fracflux_w2 = FloatField(null=True)
    unwise_qf_w1 = FloatField(null=True)
    unwise_qf_w2 = FloatField(null=True)
    unwise_rchi2_w1 = FloatField(null=True)
    unwise_rchi2_w2 = FloatField(null=True)
    unwise_flags_unwise_w2 = FloatField(null=True)
    unwise_flags_info_w2 = FloatField(null=True)
    unwise_w1mag = FloatField(null=True)
    unwise_w1err = FloatField(null=True)
    unwise_w2mag = FloatField(null=True)
    unwise_w2err = FloatField(null=True)
    mircatalog = TextField(null=True)
    glimpse_sep = FloatField(null=True)
    glimpse_n_nir = IntegerField(null=True)
    glimpse_ks_share = FloatField(null=True)
    glimpse_is_brightest = BooleanField(null=True)
    unwise_sep = FloatField(null=True)
    unwise_n_nir = IntegerField(null=True)
    unwise_ks_share = FloatField(null=True)
    unwise_is_brightest = BooleanField(null=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    hats_norder = SmallIntegerField(null=True, index=True)
    hats_dir = BigIntegerField(null=True, index=True)
    hats_npix = BigIntegerField(null=True, index=True)

    unwise = ForeignKeyField(
        unWISE,
        field="unwise_objid",
        column_name="unwise_objid",
        backref="+",
        index=True,
        null=True,
    )

    class Meta:
        table_name = "hic_v1"


class Version(CatalogdbModel):
    """Model for the version table."""

    id = AutoField()
    plan = TextField(null=False)
    run_id = IntegerField(null=False)
    tag = TextField(null=False)

    class Meta:
        table_name = "version"
        use_reflection = False


class Catalog(CatalogdbModel):
    catalogid = BigIntegerField(primary_key=True)
    healpix_29 = BigIntegerField(null=True, index=True)
    ra = DoubleField(null=True)
    dec = DoubleField(null=True)
    pmra = FloatField(null=True)
    pmdec = FloatField(null=True)
    epoch = FloatField(null=True)
    parallax = FloatField(null=True)
    added_by = TextField(null=True, index=True)
    added_on = DateTimeField(null=True)

    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog"


class CatalogToAllWise(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        AllWise,
        field="cntr",
        column_name="cntr",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_allwise"


class CatalogToDue_Rhythm_Superset(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        DueRhythmSuperset,
        field="catalogid_v1",
        column_name="catalogid_v1",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_due_rhythm_superset"


class CatalogToeRASSC3_Main_LS10_Public_27jul2026(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        eRASSC3_Main_LS10_Public_27jul2026,
        field="ero_ls10_fullid",
        column_name="ero_ls10_fullid",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_erassc3_main_ls10_public_27jul2026"


class CatalogToGaia_DR3(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        Gaia_DR3,
        field="source_id",
        column_name="source_id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_gaia_dr3_source"


class CatalogToHIC_v1(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        HIC_v1,
        field="hge_id",
        column_name="hge_id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_hic_v1"


class CatalogToSDSS5_Skies_v2(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        SDSS5_Skies_v2,
        field="pix_32768",
        column_name="pix_32768",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_sdss5_skies_v2"


class CatalogToSDSS_DR16_QSO(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        SDSS_DR16_QSO,
        field="id",
        column_name="id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_sdss_dr16_qso"


class CatalogToSDSS_DR20_QSO_Prop_v6_2_1(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        SDSS_DR20_QSO_Prop_v6_2_1,
        field="id",
        column_name="id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_sdss_dr20_qso_prop_v6_2_1"


class CatalogToTwoMassPSC(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        TwoMassPSC,
        field="pts_key",
        column_name="pts_key",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_twomass_psc"


class CatalogToTycho2(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        Tycho2,
        field="tycid",
        column_name="tycid",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_tycho2"


class CatalogToTriggerTarget(CatalogdbModel):
    pk = BigAutoField(primary_key=True)
    healpix_29 = BigIntegerField(null=True)
    distance = DoubleField(null=True)
    best = BooleanField(null=True)
    added_by_phase = SmallIntegerField(null=True)
    added_on = DateTimeField(null=True)

    catalog = ForeignKeyField(
        Catalog,
        field="catalogid",
        column_name="catalogid",
        backref="+",
        null=True,
    )
    version = ForeignKeyField(
        Version,
        field="id",
        column_name="version_id",
        backref="+",
        null=True,
        index=True,
    )
    target = ForeignKeyField(
        Tycho2,
        field="trigger_id",
        column_name="trigger_id",
        backref="+",
        null=True,
        index=True,
    )

    class Meta:
        table_name = "catalog_to_trigger_target"
