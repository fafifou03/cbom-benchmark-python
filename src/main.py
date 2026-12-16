from importlib import import_module
import sys

suite = {
    "A001-L05": "level05.a001_l05",
    "A002-L05": "level05.a002_l05",
    "A003-L05": "level05.a003_l05",
    "A004-L05": "level05.a004_l05",
    "A005-L05": "level05.a005_l05",
    "A006-L05": "level05.a006_l05",
    "A007-L05": "level05.a007_l05",
    "A008-L05": "level05.a008_l05",
    "A009-L05": "level05.a009_l05",
    "A010-L05": "level05.a010_l05",
    "A011-L05": "level05.a011_l05",
    "A012-L05": "level05.a012_l05",
    "A013-L05": "level05.a013_l05",
    "A014-L05": "level05.a014_l05",
    "A015-L05": "level05.a015_l05",
    "A016-L05": "level05.a016_l05",
    "A017-L05": "level05.a017_l05",
    "A018-L05": "level05.a018_l05",
    "A019-L05": "level05.a019_l05",
    "A020-L05": "level05.a020_l05",
    "A021-L05": "level05.a021_l05",
    "A022-L05": "level05.a022_l05",
    "A023-L05": "level05.a023_l05",
    "A024-L05": "level05.a024_l05",
    "A025-L05": "level05.a025_l05",
    "A026-L05": "level05.a026_l05",
    "A027-L05": "level05.a027_l05",
    "A028-L05": "level05.a028_l05",
    "A029-L05": "level05.a029_l05",
    "A030-L05": "level05.a030_l05",
    "A031-L05": "level05.a031_l05",
    "A032-L05": "level05.a032_l05",
    "A033-L05": "level05.a033_l05",
    "A034-L05": "level05.a034_l05",
    "A035-L05": "level05.a035_l05",
    "A036-L05": "level05.a036_l05",
    "A037-L05": "level05.a037_l05",
    "A038-L05": "level05.a038_l05",
    "A039-L05": "level05.a039_l05",
    "A040-L05": "level05.a040_l05",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
