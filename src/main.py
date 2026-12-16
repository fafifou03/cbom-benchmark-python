from importlib import import_module
import sys

suite = {
    "A001-L02": "level02.a001_l02",
    "A002-L02": "level02.a002_l02",
    "A003-L02": "level02.a003_l02",
    "A004-L02": "level02.a004_l02",
    "A005-L02": "level02.a005_l02",
    "A006-L02": "level02.a006_l02",
    "A007-L02": "level02.a007_l02",
    "A008-L02": "level02.a008_l02",
    "A009-L02": "level02.a009_l02",
    "A010-L02": "level02.a010_l02",
    "A011-L02": "level02.a011_l02",
    "A012-L02": "level02.a012_l02",
    "A013-L02": "level02.a013_l02",
    "A014-L02": "level02.a014_l02",
    "A015-L02": "level02.a015_l02",
    "A016-L02": "level02.a016_l02",
    "A017-L02": "level02.a017_l02",
    "A018-L02": "level02.a018_l02",
    "A019-L02": "level02.a019_l02",
    "A020-L02": "level02.a020_l02",
    "A021-L02": "level02.a021_l02",
    "A022-L02": "level02.a022_l02",
    "A023-L02": "level02.a023_l02",
    "A024-L02": "level02.a024_l02",
    "A025-L02": "level02.a025_l02",
    "A026-L02": "level02.a026_l02",
    "A027-L02": "level02.a027_l02",
    "A028-L02": "level02.a028_l02",
    "A029-L02": "level02.a029_l02",
    "A030-L02": "level02.a030_l02",
    "A031-L02": "level02.a031_l02",
    "A032-L02": "level02.a032_l02",
    "A033-L02": "level02.a033_l02",
    "A034-L02": "level02.a034_l02",
    "A035-L02": "level02.a035_l02",
    "A036-L02": "level02.a036_l02",
    "A037-L02": "level02.a037_l02",
    "A038-L02": "level02.a038_l02",
    "A039-L02": "level02.a039_l02",
    "A040-L02": "level02.a040_l02",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
