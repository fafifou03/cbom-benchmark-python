from importlib import import_module
import sys

suite = {
    "A001-L01": "level01.a001_l01",
    "A002-L01": "level01.a002_l01",
    "A003-L01": "level01.a003_l01",
    "A004-L01": "level01.a004_l01",
    "A005-L01": "level01.a005_l01",
    "A006-L01": "level01.a006_l01",
    "A007-L01": "level01.a007_l01",
    "A008-L01": "level01.a008_l01",
    "A009-L01": "level01.a009_l01",
    "A010-L01": "level01.a010_l01",
    "A011-L01": "level01.a011_l01",
    "A012-L01": "level01.a012_l01",
    "A013-L01": "level01.a013_l01",
    "A014-L01": "level01.a014_l01",
    "A015-L01": "level01.a015_l01",
    "A016-L01": "level01.a016_l01",
    "A017-L01": "level01.a017_l01",
    "A018-L01": "level01.a018_l01",
    "A019-L01": "level01.a019_l01",
    "A020-L01": "level01.a020_l01",
    "A021-L01": "level01.a021_l01",
    "A022-L01": "level01.a022_l01",
    "A023-L01": "level01.a023_l01",
    "A024-L01": "level01.a024_l01",
    "A025-L01": "level01.a025_l01",
    "A026-L01": "level01.a026_l01",
    "A027-L01": "level01.a027_l01",
    "A028-L01": "level01.a028_l01",
    "A029-L01": "level01.a029_l01",
    "A030-L01": "level01.a030_l01",
    "A031-L01": "level01.a031_l01",
    "A032-L01": "level01.a032_l01",
    "A033-L01": "level01.a033_l01",
    "A034-L01": "level01.a034_l01",
    "A035-L01": "level01.a035_l01",
    "A036-L01": "level01.a036_l01",
    "A037-L01": "level01.a037_l01",
    "A038-L01": "level01.a038_l01",
    "A039-L01": "level01.a039_l01",
    "A040-L01": "level01.a040_l01",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
