from importlib import import_module
import sys

suite = {
    "A001-L04": "level04.a001_l04",
    "A002-L04": "level04.a002_l04",
    "A003-L04": "level04.a003_l04",
    "A004-L04": "level04.a004_l04",
    "A005-L04": "level04.a005_l04",
    "A006-L04": "level04.a006_l04",
    "A007-L04": "level04.a007_l04",
    "A008-L04": "level04.a008_l04",
    "A009-L04": "level04.a009_l04",
    "A010-L04": "level04.a010_l04",
    "A011-L04": "level04.a011_l04",
    "A012-L04": "level04.a012_l04",
    "A013-L04": "level04.a013_l04",
    "A014-L04": "level04.a014_l04",
    "A015-L04": "level04.a015_l04",
    "A016-L04": "level04.a016_l04",
    "A017-L04": "level04.a017_l04",
    "A018-L04": "level04.a018_l04",
    "A019-L04": "level04.a019_l04",
    "A020-L04": "level04.a020_l04",
    "A021-L04": "level04.a021_l04",
    "A022-L04": "level04.a022_l04",
    "A023-L04": "level04.a023_l04",
    "A024-L04": "level04.a024_l04",
    "A025-L04": "level04.a025_l04",
    "A026-L04": "level04.a026_l04",
    "A027-L04": "level04.a027_l04",
    "A028-L04": "level04.a028_l04",
    "A029-L04": "level04.a029_l04",
    "A030-L04": "level04.a030_l04",
    "A031-L04": "level04.a031_l04",
    "A032-L04": "level04.a032_l04",
    "A033-L04": "level04.a033_l04",
    "A034-L04": "level04.a034_l04",
    "A035-L04": "level04.a035_l04",
    "A036-L04": "level04.a036_l04",
    "A037-L04": "level04.a037_l04",
    "A038-L04": "level04.a038_l04",
    "A039-L04": "level04.a039_l04",
    "A040-L04": "level04.a040_l04",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
