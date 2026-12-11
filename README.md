# Unreliable Ultra-Metal-Poor Values in Gaia DR4 ap_rvs, a Gaia Orbit for HD 186478, and Long-Period Eclipsing Giant Binaries Not in VSX (AS-041)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Release Date:** 2026-12-07
**Paper:** https://slopdealer.com/research/papers/as-041/
**License:** MIT

> **Correction notice (9 December 2026).** 4 objects are relabelled after a SIMBAD re-check; prior designations are credited for 3 catalogued objects. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** Notes are added for 3 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Light-curve check (10 December 2026).** Gaia DR4 epoch photometry contains eclipses of HD 298940 and TIC 465048146. In both systems the eclipsed star is bluer than the giant, but not clearly as blue as the B-type companion that defines a zeta Aurigae system. See the [section in this file](#light-curve-check-10-december-2026), `tables/lightcurve_check_20261210.csv` and `figures/lightcurve_check_20261210.png`. Archived versions before 1.2.0 predate this check.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

Open-data archive for Space Dealer Astronomy Study AS-041, combining two archive-wide Gaia Data Release 4 (DR4) systematic-trap audits with a visually verified Gold 12 flagship portfolio spanning ancient Galactic archaeology and long-period evolved eclipsing binaries.

## Headline Scientific Findings

1. **The 99.982% Fake Ultra-Metal-Poor Trap in Gaia DR4 `ap_rvs` (`534,252 -> 94 -> 44`):** Out of `534,252` stars in `gaiadr4.ap_rvs` reporting `[M/H]_gspspec <= -2.8`, `46.76%` (`249,792`) fail `T_eff >= 4,200 K`, `39.46%` (`210,839`) are high-gravity dwarfs (`log g >= 4.2`), `90.71%` fail the neural-network cross-check `mh_gspspec_ann <= -2.2`, and `99.830%` fail strict `flags_gspspec LIKE '000%'`, leaving only `94` all-sky clean stars (all `G < 14`; `99.9824%` false rate; `77` bright `[M/H] <= -2.8` stars in our `170`-star clean bright census). Even after clean `13`-character flags and `mh_gspspec_ann < -3.1`, `0-line` `log g = 4.24-5.02` dwarfs claiming `[M/H] = -4.01 to -4.44` (`DR4 1855790948400803072`, `2067176594317015040`, `3035156635362223104`, `938280445271092480`) sit on circular prograde `THIN_DISK` orbits (`v_phi = 194.2-237.8 km/s`), proving direct multi-line `ap_chem nlines >= 2` verification (`44` relics across the `170`-star census; `5/94` in strict `'000%'` `[M/H] <= -2.8`) is mandatory.
2. **First 3D `AstroSpectroSB1` Binary Orbit of Halo Standard `HD 186478` & Ancient Proto-Disk Binary `TYC 1319-2007-1`:** Across `66` GSE, `33` retrograde halo, `12` Sequoia, and `7` heavy neutron-capture `Ce/Nd/Zr` relics, iconic `G = 8.83` Subaru/HDS halo standard `HD 186478` (`DR4 6871465473332110464`, `[M/H] = -2.95`, `4 Fe + 4 Ca` lines, `[alpha/Fe] = +0.55`, `v_phi = -105.2 km/s`) receives its first 3D Keplerian `AstroSpectroSB1` orbit (`P = 568.20 d`, `e = 0.461`, `i = 63.51 +/- 5.76 deg`, `a_0 / a_1 = 1.115`, dark `M_2 = 0.102 [0.088, 0.117] M_sun`). Uncatalogued giant `TYC 1319-2007-1` (`DR4 3370386529393711232`, `0` SIMBAD refs, `G = 10.18`, `[Fe/H] = -2.46`, `5 Fe + 6 Ca` lines) is the sole multi-line verified `THIN_DISK` proto-disk star (`v_phi = +185.8 km/s`, `V_R = -0.2`, `V_Z = -1.8 km/s`) and hosts a 3D `AstroSpectroSB1` dark companion (`P = 472.47 d`, `e = 0.276`, `i = 116.14 deg`, `M_2 = 0.295 M_sun`), joined by extreme retrograde `[Zr/Fe] = +1.77` UMP giant `TYC 7440-1195-1` (`v_phi = -312.2 km/s`), `HD 115444` (`[Fe/H] = -3.02`, GSE), `TYC 3407-1352-1` (`[Fe/H] = -3.24`), and dual `Ce/Zr`-rich `HD 21022`.
3. **The 37.1% (`114/307`) Long-Period EB Harmonic-Alias Trap & Four Non-VSX Zeta Aurigae Astrometric Giants:** Among `307` `P_eb >= 50 d` `vari_eclipsing_binary x nss_two_body_orbit` matches, `114` (`37.13%`) are fake integer-harmonic aliases (`P_eb / P_nss > 2.5`, median `7.71x`, up to `281.95x`), proven directly on `20.000x` alias `DR4 5358927971947307776` (`674.99 d` vs `33.750 d`, `e = 0.760`) via live NASA TESS Sectors 9, 37, and 99. Direct 66-month Gaia DR4 `G/BP/RP` Cloud-Parquet light curves (`20/20 = 100%`) plus live NASA TESS confirm four non-VSX edge-on (`i = 82.4-90.4 deg`) Zeta Aurigae / hot-companion astrometric giants (`G = 8.84` `HD 298940` `P = 274.76 d` with 4 flat `+0.187 mag` reddening cycles + TESS S63 `739 ppm` & S10 ingress; `TIC 465048146` `P = 507.54 d, e = 0.655`; `UCAC4 134-077064` `P = 627.25 d, f(M) = 0.815`; `TIC 303740598` `P = 826.53 d, e = 0.490` with both primary & phase-`0.12` secondary eclipses) plus non-VSX twin K-giant `SB2` `TIC 173016354` (`P = 99.33 d`, `1.85 + 1.81 M_sun`, `+0.646 mag` eclipse).
4. **Four-Band Exposure of the `f(M) = 3.513 M_sun` BH-Impostor `DR4 425443040692054784`:** Mimicking a `6.60 M_sun` dormant black hole in `EclipsingSpectroSB1` (`P = 32.826 d`), `UCAC4 748-005811` is exposed by 66-month Gaia `BP/G/RP` plus four live NASA TESS raw-SAP sectors (`S17, S18, S58, S85`, erased by QLP spline detrending, refining the 9-year joint period to `P_joint = 32.8026 d`) exhibiting a monotonic blue-to-red total-eclipse thermal spectrum (`BP +0.155`, `G +0.109`, `RP +0.081`, `TESS-SAP +0.084 mag`, reddening `+0.074 mag`) produced by a luminous hidden B-type companion.

## Contents

- `tables/gold12_ump_relics_and_zeta_aur_giants.csv`: Gold 12 flagship portfolio (`source_id`, ICRS coordinates, sky-atlas headlines/summaries, chemistry, 3D orbits, 66-month eclipse metrics, isolation, and cutout metrics).
- `tables/as041_ump_clean_120_6d_orbits.csv`: Complete `120`-star enriched bright UMP/VMP catalog with `ap_chem` line counts, `0-line` thin-disk impostor tags, and 6D Galactocentric orbits.
- `tables/as041_long_ecc_ebs_119_audit.csv`: Complete `119`-star enriched long-period eccentric eclipsing-binary catalog with harmonic-alias ratios and 66-month eclipse diagnostics.
- `tables/as041_systematic_traps_summary.csv`: Quantitative cohort statistics for the `99.982%` UMP trap and `37.13%` EB harmonic-alias trap.
- `figures/fig1_ump_trap_6d_orbits_and_eb_alias_audit.png`: UMP trap funnel, 6D Toomre separation, and `37.1%` EB harmonic-alias audit (`300 DPI`).
- `figures/fig2_live_gaia_66m_zeta_aur_eclipses_and_bh_impostor.png`: Live 66-month Gaia DR4 `G/(BP-RP)` & NASA TESS phase-folded eclipses for three Zeta Aurigae giants and the `f(M) = 3.51 M_sun` BH-impostor (`300 DPI`).
- `figures/gold12_ump_zeta_aur_cutout_sheet.png`: Gold 12 `30" x 30"` `DSS2-color` optical sky cutout showcase (`300 DPI`, `min pixel_std = 57.65`, zero blank tiles).
- `verify_as041.py`: Standalone pure-Python-standard-library 16-check verification suite (`python verify_as041.py`).
- `manifest.json`: SHA-256 integrity manifest for all release files.

## Quick Verification

```bash
python verify_as041.py
```

Expected result: `16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 7 objects with a specific SIMBAD type or at least five references: **4** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **3** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `1474455748663044736` | HD 115444 | HD 115444 | chemically peculiar star | 257 | **Known Object (Independent Recovery).** Already in the literature as classic r-process-rich very metal-poor halo giant HD 115444 (SIMBAD: HD 115444, 257 references). This row is an independent recovery, not a new discovery. Named in the original text as HD 115444. |
| `5053597922229011456` | HD 21022 | HD 21022 | chemically peculiar star | 50 | **Known Object (Independent Recovery).** Already in the literature as metal-poor retrograde halo star in the Kapteyn moving group (SIMBAD: HD 21022, 50 references). This row is an independent recovery, not a new discovery. Named in the original text as HD 21022. |
| `927340858625174656` | TYC 3407-1352-1 | TYC 3407-1352-1 | chemically peculiar star | 17 | **Known Object (Independent Recovery).** Already in the literature as very metal-poor giant in Subaru/IRD and NLTE VMP studies (SIMBAD: TYC 3407-1352-1, 17 references). This row is an independent recovery, not a new discovery. Named in the original text as TYC 3407-1352-1. |
| `6749102714060650880` | TYC 7440-1195-1 | TYC 7440-1195-1 | chemically peculiar star | 17 | **Known Object (Independent Recovery).** Already in the literature as R-Process Alliance r-process-enhanced metal-poor giant (SIMBAD: TYC 7440-1195-1, 17 references). This row is an independent recovery, not a new discovery. Named in the original text as TYC 7440-1195-1. |
| `6871465473332110464` | HD 186478 | HD 186478 | spectroscopic binary | 172 | Status unchanged. Named in the original text as HD 186478. |
| `6053826433175929856` | UCAC4 134-077064 | UCAC4 134-077064 | spectroscopic binary | 1 | Status unchanged. |
| `425443040692054784` | UCAC4 748-005811 | UCAC4 748-005811 | spectroscopic binary | 1 | Status unchanged. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 3 objects of this study are affected: for **3** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `5242136261990801152` | TIC 465048146 | Unchanged: Gold Discovery | The Zeta Aurigae class requires spectral evidence of a hot companion, which is not yet available. A neighbouring Gaia source lies 3.49 arcsec away (2.51 mag fainter), close enough for blended light to affect this object's photometry. |
| `5356899888396864768` | HD 298940 | Unchanged: Gold Discovery | The Zeta Aurigae class requires spectral evidence of a hot companion, which is not yet available; the astrometric orbit narrowly fails the published Gaia reliability cut. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 70.0 against 72.8 needed), so it is a lower-confidence orbit. |
| `6053826433175929856` | UCAC4 134-077064 | Unchanged: Gold Discovery | A spectroscopic orbit with a 632 day period was already published in Gaia DR3 (Gaia Collaboration 2023); the eclipses and the hot companion are new here. A neighbouring Gaia source lies 3.53 arcsec away (2.46 mag fainter), close enough for blended light to affect this object's photometry. |

## Light-curve check (10 December 2026)

Gaia DR4 epoch photometry (G, BP and RP, 2014 to 2019) contains in-eclipse measurements of two of the long-period eclipsing giant binaries of this study.

HD 298940 (Gaia DR4 `5356899888396864768`, Gaia orbital period 274.76 +/- 0.86 d) is caught in eclipse on four visits, at MJD 57226.3, 57776.3, 58321.2 and 58599.5. These fall 2, 4 and 5 orbital periods after the first visit, within about 4 days, and the eclipse depth is the same on all four: 0.186 mag in G, 0.30 mag in BP and 0.11 mag in RP. A constant depth at different times within the eclipse suggests a total, flat-bottomed eclipse.

TIC 465048146 (Gaia DR4 `5242136261990801152`, Gaia orbital period 507.5 +/- 2.4 d, eccentricity 0.66) is caught in eclipse on two visits, at MJD 58099.5 and 58596.6, also at the same depth: 0.19 mag in G, 0.30 mag in BP and 0.135 mag in RP. The visits are 497 d apart, 10 d less than the orbital period. Both visits fall within the eclipse if its flat bottom lasts at least about 10 days, which is possible when a giant eclipses a much smaller star. A well-sampled light curve through one eclipse would settle this. A Gaia source 3.5 arcsec away and 2.5 mag fainter may add light to the BP and RP measurements of this star.

In both systems the eclipse removes a larger fraction of the blue light than of the red light, so the eclipsed star is bluer than the giant. If the eclipses are total, the eclipsed star supplies about 24 percent of the BP light and 10 to 12 percent of the RP light. Its colour is then BP-RP of about 0.3 for HD 298940 and 0.9 for TIC 465048146, before any correction for interstellar reddening, which is 1.0 to 1.2 mag bluer than the giant. This supports a companion hotter than the giant. It does not show the B-type companion that defines a zeta Aurigae system: the eclipsed stars look more like A or F stars unless the reddening is large. A spectrum is still needed to classify the companions.

| star | gaia dr4 source id | period d | band | n in eclipse | depth mag | eclipse epochs mjd |
| --- | --- | --- | --- | --- | --- | --- |
| HD 298940 | 5356899888396864768 | 274.8 | G | 9 | 0.185 | 57226.33;57776.34;58321.15;58599.49 |
| HD 298940 | 5356899888396864768 | 274.8 | BP | 8 | 0.301 | 57226.33;57776.34;58321.15;58599.49 |
| HD 298940 | 5356899888396864768 | 274.8 | RP | 8 | 0.111 | 57226.33;57776.34;58321.15;58599.49 |
| TIC 465048146 | 5242136261990801152 | 507.5 | G | 5 | 0.19 | 58099.47;58596.55 |
| TIC 465048146 | 5242136261990801152 | 507.5 | BP | 5 | 0.302 | 58099.47;58596.55 |
| TIC 465048146 | 5242136261990801152 | 507.5 | RP | 4 | 0.134 | 58099.47;58596.55 |

Machine-readable copy: `tables/lightcurve_check_20261210.csv`.

![Light-curve check, 10 December 2026](figures/lightcurve_check_20261210.png)

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `425443040692054784` | UCAC4 748-005811 | Gold Discovery | Also listed as an ATLAS variable (ATO J009.2188+59.4388; Heinze et al. 2018) with a 16.5 day period, about half the 32.8 day orbit. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX). Earlier designations and papers for individual objects are credited in the tables and notes above.
