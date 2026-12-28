import argparse
p=argparse.ArgumentParser();p.add_argument("--price",type=float,required=True);p.add_argument("--hours",type=float,default=8)
a=p.parse_args();print(f"每天{a.hours}小时: ¥{a.price*a.hours:.2f}/天, ¥{a.price*a.hours*30:.2f}/月")
