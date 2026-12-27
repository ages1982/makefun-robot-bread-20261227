"""Proud of the Lopsided Loaf

One wordless image: a tiny earnest kitchen robot dusted in flour proudly holding a hilariously lopsided sourdough loaf.
Gate: /output/entry.png whole PNG, 1024x1024, at most 1 MiB.
"""
import os, struct
here=os.path.dirname(os.path.abspath(__file__))
data=open(os.path.join(here,"entry.png"),"rb").read()
assert data[:8]==b"\x89PNG\r\n\x1a\n"
w,h=struct.unpack(">II",data[16:24])
assert (w,h)==(1024,1024)
assert len(data)<=1048576
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.png"),"wb").write(data)
print("entry.png",len(data),"bytes")
