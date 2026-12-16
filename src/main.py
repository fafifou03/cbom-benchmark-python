from importlib import import_module
import sys

suite = {
    "A001-L07": "level07.a001_l07",
    "A002-L07": "level07.a002_l07",
    "A003-L07": "level07.a003_l07",
    "A004-L07": "level07.a004_l07",
    "A005-L07": "level07.a005_l07",
    "A006-L07": "level07.a006_l07",
    "A007-L07": "level07.a007_l07",
    "A008-L07": "level07.a008_l07",
    "A009-L07": "level07.a009_l07",
    "A010-L07": "level07.a010_l07",
    "A011-L07": "level07.a011_l07",
    "A012-L07": "level07.a012_l07",
    "A013-L07": "level07.a013_l07",
    "A014-L07": "level07.a014_l07",
    "A015-L07": "level07.a015_l07",
    "A016-L07": "level07.a016_l07",
    "A017-L07": "level07.a017_l07",
    "A018-L07": "level07.a018_l07",
    "A019-L07": "level07.a019_l07",
    "A020-L07": "level07.a020_l07",
    "A021-L07": "level07.a021_l07",
    "A022-L07": "level07.a022_l07",
    "A023-L07": "level07.a023_l07",
    "A024-L07": "level07.a024_l07",
    "A025-L07": "level07.a025_l07",
    "A026-L07": "level07.a026_l07",
    "A027-L07": "level07.a027_l07",
    "A028-L07": "level07.a028_l07",
    "A029-L07": "level07.a029_l07",
    "A030-L07": "level07.a030_l07",
    "A031-L07": "level07.a031_l07",
    "A032-L07": "level07.a032_l07",
    "A033-L07": "level07.a033_l07",
    "A034-L07": "level07.a034_l07",
    "A035-L07": "level07.a035_l07",
    "A036-L07": "level07.a036_l07",
    "A037-L07": "level07.a037_l07",
    "A038-L07": "level07.a038_l07",
    "A039-L07": "level07.a039_l07",
    "A040-L07": "level07.a040_l07",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
