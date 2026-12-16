from importlib import import_module
import sys

suite = {
    "A001-L03": "level03.a001_l03",
    "A002-L03": "level03.a002_l03",
    "A003-L03": "level03.a003_l03",
    "A004-L03": "level03.a004_l03",
    "A005-L03": "level03.a005_l03",
    "A006-L03": "level03.a006_l03",
    "A007-L03": "level03.a007_l03",
    "A008-L03": "level03.a008_l03",
    "A009-L03": "level03.a009_l03",
    "A010-L03": "level03.a010_l03",
    "A011-L03": "level03.a011_l03",
    "A012-L03": "level03.a012_l03",
    "A013-L03": "level03.a013_l03",
    "A014-L03": "level03.a014_l03",
    "A015-L03": "level03.a015_l03",
    "A016-L03": "level03.a016_l03",
    "A017-L03": "level03.a017_l03",
    "A018-L03": "level03.a018_l03",
    "A019-L03": "level03.a019_l03",
    "A020-L03": "level03.a020_l03",
    "A021-L03": "level03.a021_l03",
    "A022-L03": "level03.a022_l03",
    "A023-L03": "level03.a023_l03",
    "A024-L03": "level03.a024_l03",
    "A025-L03": "level03.a025_l03",
    "A026-L03": "level03.a026_l03",
    "A027-L03": "level03.a027_l03",
    "A028-L03": "level03.a028_l03",
    "A029-L03": "level03.a029_l03",
    "A030-L03": "level03.a030_l03",
    "A031-L03": "level03.a031_l03",
    "A032-L03": "level03.a032_l03",
    "A033-L03": "level03.a033_l03",
    "A034-L03": "level03.a034_l03",
    "A035-L03": "level03.a035_l03",
    "A036-L03": "level03.a036_l03",
    "A037-L03": "level03.a037_l03",
    "A038-L03": "level03.a038_l03",
    "A039-L03": "level03.a039_l03",
    "A040-L03": "level03.a040_l03",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
