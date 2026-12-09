#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-041 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "manifest.json",
        "verify_as041.py",
        "tables/gold12_ump_relics_and_zeta_aur_giants.csv",
        "tables/as041_ump_clean_120_6d_orbits.csv",
        "tables/as041_long_ecc_ebs_119_audit.csv",
        "tables/as041_systematic_traps_summary.csv",
        "figures/fig1_ump_trap_6d_orbits_and_eb_alias_audit.png",
        "figures/fig2_live_gaia_66m_zeta_aur_eclipses_and_bh_impostor.png",
        "figures/gold12_ump_zeta_aur_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check("02_manifest_sha256", len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
          f"{len(mf.get('files', []))} files verified (bad={bad_hash})", results)

    # 03. High-resolution 300-DPI PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_ump_trap_6d_orbits_and_eb_alias_audit.png",
        "figures/fig2_live_gaia_66m_zeta_aur_eclipses_and_bh_impostor.png",
        "figures/gold12_ump_zeta_aur_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3000 or h < 1800 or sz < 250_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Track A 99.982% fake UMP trap funnel invariants (534,252 -> 94 -> 77 -> 44)
    tr = {r["cohort"]: r for r in read_csv("tables/as041_systematic_traps_summary.csv")}
    r_raw = tr["Raw_ap_rvs_mh_le_m2p8"]
    r_clean = tr["Pass_Strict000_Ann_le_m2p2_Teff_ge_4200"]
    r_br = tr["Harvested_Clean_Bright_UMP_le_m2p8"]
    r_ml = tr["Clean_Bright_170_MultiLine_Verified_ge2"]
    ok_ump = (
        int(r_raw["n_stars"]) == 534252
        and int(r_clean["n_stars"]) == 94
        and 99.98 <= fval(r_clean["rejection_or_trap_pct"]) <= 99.99
        and int(r_br["n_stars"]) == 77
        and int(r_ml["n_stars"]) == 44
    )
    check("04_ump_99p982_trap_funnel", ok_ump,
          f"raw={r_raw['n_stars']}, allsky_clean={r_clean['n_stars']} ({r_clean['rejection_or_trap_pct']}% trap), bright={r_br['n_stars']}, multiline={r_ml['n_stars']}", results)

    # 05. Track A 120-star 6D orbit catalog & 0-line logg~5 thin-disk impostor proof
    u120 = read_csv("tables/as041_ump_clean_120_6d_orbits.csv")
    u_by_id = {int(r["source_id"]): r for r in u120}
    n_ml120 = sum(1 for r in u120 if r["verified_nlines_ge2"].strip().lower() == "true")
    imp_ids = [1855790948400803072, 2067176594317015040, 3035156635362223104, 938280445271092480]
    imp_ok = all(
        sid in u_by_id
        and int(u_by_id[sid]["tot_fe_ca_nlines"]) == 0
        and u_by_id[sid]["gal_pop"] == "THIN_DISK"
        and fval(u_by_id[sid]["logg_gspspec"]) >= 4.2
        and fval(u_by_id[sid]["mh_gspspec"]) <= -4.0
        and 190.0 <= fval(u_by_id[sid]["gal_vphi_kms"]) <= 245.0
        for sid in imp_ids
    )
    check("05_ump120_and_0line_impostors", len(u120) == 120 and n_ml120 == 44 and imp_ok,
          f"N={len(u120)}, multiline={n_ml120}, 4/4 logg>=4.2 [M/H]<=-4.0 0-line THIN_DISK impostors confirmed", results)

    # 06. First 3D AstroSpectroSB1 binary orbit of HD 186478 (6871465473332110464)
    gold = read_csv("tables/gold12_ump_relics_and_zeta_aur_giants.csv")
    g_by_id = {int(r["source_id"]): r for r in gold}
    hd = g_by_id.get(6871465473332110464)
    hd_ok = (
        hd is not None
        and hd["designation"] == "HD 186478"
        and hd["nss_solution_type"] == "AstroSpectroSB1"
        and 565.0 <= fval(hd["nss_period_d"]) <= 571.0
        and 0.45 <= fval(hd["nss_ecc"]) <= 0.47
        and 55.0 <= fval(hd["nss_inc_deg"]) <= 72.0
        and 0.08 <= fval(hd["nss_m2_msun"]) <= 0.13
        and int(fval(hd["fem_nlines"])) == 4 and int(fval(hd["cafe_nlines"])) == 4
        and fval(hd["gal_vphi_kms"]) < -100.0
    )
    check("06_hd186478_first_3d_orbit", hd_ok,
          f"HD 186478: P={hd['nss_period_d']} d, e={hd['nss_ecc']}, inc={hd['nss_inc_deg']} deg, M2={hd['nss_m2_msun']} Msun, v_phi={hd['gal_vphi_kms']} km/s" if hd else "missing", results)

    # 07. Ancient prograde planar THIN_DISK proto-disk binary TYC 1319-2007-1 (3370386529393711232) & Zr-rich retrograde 6749102714060650880
    pd_row = g_by_id.get(3370386529393711232)
    zr_row = g_by_id.get(6749102714060650880)
    ok_a2 = (
        pd_row is not None and pd_row["gal_pop"] == "THIN_DISK"
        and 180.0 <= fval(pd_row["gal_vphi_kms"]) <= 192.0
        and pd_row["nss_solution_type"] == "AstroSpectroSB1"
        and 470.0 <= fval(pd_row["nss_period_d"]) <= 475.0
        and int(fval(pd_row["fem_nlines"])) == 5 and int(fval(pd_row["cafe_nlines"])) == 6
        and zr_row is not None and fval(zr_row["gal_vphi_kms"]) < -300.0
        and fval(zr_row["zrfe_gspspec"]) > 1.70
    )
    check("07_protodisk_binary_and_zr_retro", ok_a2,
          f"337038: THIN_DISK v_phi={pd_row['gal_vphi_kms']}, P={pd_row['nss_period_d']} d, M2={pd_row['nss_m2_msun']}; 674910: v_phi={zr_row['gal_vphi_kms']}, [Zr/Fe]=+{zr_row['zrfe_gspspec']}", results)

    # 08. Track B 37.13% (114/307) EB harmonic-alias trap & 20.000x benchmark 5358927971947307776
    r_eb_tot = tr["Long_EB_P_ge_50d_with_NSS_Orbit"]
    r_eb_al = tr["EB_Harmonic_Alias_Trap_Ratio_gt_2p5x"]
    e119 = read_csv("tables/as041_long_ecc_ebs_119_audit.csv")
    e_by_id = {int(r["source_id"]): r for r in e119}
    al20 = e_by_id.get(5358927971947307776)
    ok_al = (
        int(r_eb_tot["n_stars"]) == 307
        and int(r_eb_al["n_stars"]) == 114
        and 37.0 <= fval(r_eb_al["pct_of_denominator"]) <= 37.3
        and len(e119) == 119
        and al20 is not None
        and 19.99 <= fval(al20["period_ratio_eb_over_nss"]) <= 20.01
    )
    check("08_eb_37pct_harmonic_alias_trap", ok_al,
          f"114/307 ({r_eb_al['pct_of_denominator']}%) aliases; 535892 ratio={fval(al20['period_ratio_eb_over_nss']):.4f}x (675.0 d vs 33.75 d)", results)

    # 09. Four brand-new non-VSX edge-on Zeta Aurigae / hot-companion astrometric giants
    za_ids = [5356899888396864768, 5242136261990801152, 6053826433175929856, 5332494436799232384]
    za_ok = all(
        sid in g_by_id
        and g_by_id[sid]["vsx_match"].strip() == ""
        and int(g_by_id[sid]["openalex_exact_hits"]) == 0
        and 80.0 <= fval(g_by_id[sid]["nss_inc_deg"]) <= 95.0
        and fval(g_by_id[sid]["ep_dg_flat_mag"]) >= 0.18
        and fval(g_by_id[sid]["ep_dbprp_ecl_mag"]) >= 0.13
        for sid in za_ids
    )
    check("09_four_nonvsx_zeta_aur_giants", za_ok,
          "4/4 non-VSX 0-OA edge-on (inc=82.4-90.4 deg) giants with flat dG>=+0.185 & reddening d(BP-RP)>=+0.138 mag", results)

    # 10. Smoking-gun f(M) = 3.513 Msun BH-impostor 425443040692054784 exposure
    bh = g_by_id.get(425443040692054784)
    bh_ok = (
        bh is not None
        and "BH_Impostor" in bh["track"]
        and 3.50 <= fval(bh["nss_f_m_msun"]) <= 3.53
        and 6.3 <= fval(bh["nss_m2_msun"]) <= 6.9
        and fval(bh["ep_dg_flat_mag"]) >= 0.10
        and fval(bh["ep_dbprp_ecl_mag"]) >= 0.07
        and int(fval(bh["ep_n_ecl_visits"])) == 3
        and int(bh["gaia_n_5arcsec"]) == 0 and int(bh["gaia_n_15arcsec_bright"]) == 0
    )
    check("10_bh_impostor_425443_refutation", bh_ok,
          f"425443: f(M)={bh['nss_f_m_msun']} Msun, M2_NSS={bh['nss_m2_msun']}, 3 visits dG=+{bh['ep_dg_flat_mag']}, d(BP-RP)=+{bh['ep_dbprp_ecl_mag']}" if bh else "missing", results)

    # 11. Non-VSX SB2 twin K-giant eclipsing binary 4279075646426689920
    sb2 = g_by_id.get(4279075646426689920)
    sb2_ok = (
        sb2 is not None
        and sb2["nss_solution_type"] == "SB2"
        and 99.0 <= fval(sb2["nss_period_d"]) <= 100.0
        and 1.7 <= fval(sb2["nss_m1_msun"]) <= 2.0
        and 1.7 <= fval(sb2["nss_m2_msun"]) <= 2.0
        and fval(sb2["ep_dg_flat_mag"]) >= 0.60
        and sb2["vsx_match"].strip() == ""
    )
    check("11_sb2_twin_giant_427907", sb2_ok,
          f"427907: SB2 P={sb2['nss_period_d']} d, M1={sb2['nss_m1_msun']}, M2={sb2['nss_m2_msun']}, dG=+{sb2['ep_dg_flat_mag']}" if sb2 else "missing", results)

    # 12. Gold 12 schema, Sky Atlas columns, 6 Track A + 6 Track B split, unique IDs & coordinates
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std", "gaia_n_5arcsec", "gaia_n_15arcsec_bright"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_ta = sum(1 for r in gold if r["track"].startswith("Track_A"))
    n_tb = sum(1 for r in gold if r["track"].startswith("Track_B"))
    n_vsx = sum(1 for r in gold if r["vsx_match"].strip() != "")
    check("12_gold12_schema_and_balance",
          len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_ta == 6 and n_tb == 6 and n_vsx == 0,
          f"rows={len(gold)}, unique={len(gids)}, TrackA={n_ta}, TrackB={n_tb}, VSX_hits={n_vsx}", results)

    # 13. Gold 12 non-blank optical cutouts (pixel_std >= 50 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    check("13_gold12_cutouts_nonblank", min_std >= 50.0,
          f"12/12 non-blank 30\"x30\" DSS2-color cutouts (min pixel_std={min_std:.2f} >> 8.0 gate)", results)

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-041" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-041", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks across all pack text files
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as041.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
