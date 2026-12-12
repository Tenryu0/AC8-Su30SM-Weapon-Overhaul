"""Steam Build 26581806 only. python -B fix3/source/build.py. Local files, no install."""
import sys, struct, math, shutil, zipfile, subprocess, os
from pathlib import Path

if not __debug__: raise SystemExit("Do not disable checks")
sys.dont_write_bytecode=True
home=Path(__file__).resolve().parents[1]
root=home.parent
sys.path[:0]=[str(root),str(root/"regression")]
from audit import (pc,dc,tc,keys,read,unpack,setup,exts,ob,io,Package,slotclasses,
                   sha,save,load,package_id,store,u64)
from fix import record_layout,write_raw
from overhaul.source.build import pub,diff,digest

name="AC8_Su30SM_Weapon_Overhaul_Fix3"
previous="AC8_Su30SM_Weapon_Overhaul_Fix2"
original=root/"fix2/release"
fix2sha="ccb0f7b24f7f31b136143651f04e356ccf68dbdc3e51cd3458cc9662a46ee14d"
s2=root/"stage2"
ids=[15,21,18]
classes=["BP_plwp_hvaa_r0","BP_plwp_qaam_r0","BP_plwp_lagm_r0"]
models=["SM_w_saam_r0","SM_w_qaam_r0","SM_w_lasm_r0"]
counts=[(30,16),(24,12),(26,14)]
docs=["README_INSTALL.md","README_UNINSTALL.md","STATIC-REPORT.md"]
def protected():
    return {p.relative_to(root).as_posix():digest(p) for k in
            ["archives","original","stage2","stage3","stage4","stage4_r2","overhaul","regression","fix2","fix3/source"]
            for p in sorted((root/k).rglob("*")) if p.is_file()}

def ammo(obj):
    # Locate the repeated unversioned triple, keeping all records except row 0 intact.
    b=obj.body
    assert b[26:30]==bytes.fromhex("80170800") and struct.unpack_from("<I",b,39)[0]==31
    raw=[i for i in range(0,len(b)-31) if b[i:i+2]==b[i+10:i+12]==b[i+20:i+22]==b"\x00\x05"
         and b[i+30:i+32]==b"\x80\x05"]
    assert len(raw)==31 and all(y-x==1021 for x,y in zip(raw,raw[1:]))
    rows=[[struct.unpack_from("<ii",b,i+2+10*j) for j in range(3)] for i in raw]
    g=[math.gcd(*(n for r in rows for n in r[j])) for j in range(3)]
    return dict(ids=list(b[30:33]),triple_start=raw[0],first=rows[0],gcd=g,
                other_rows=rows[1:],tail_sha256=sha(b[raw[0]+30:]))


def samples():
    global base,base_h,manifest,layout,p0,d0,t0,targets,original_rows,mode_ref
    assert digest(root/"archives/26581806-r2/baseline.zip")=="db7fdec56b7f6c98ba174bd93578150c59b98269639d4821eba2b91e5b6f8406"
    for file,h in load(home/"source/inputs.json").items():
        assert digest(root/file)==h,file
    src=checks/"Fix2-ZIP"
    unpack(src,original,previous,fix2sha)
    base,base_h,manifest=read(src)
    layout=record_layout(src)
    assert layout["container_id"]=="a5b40765d152f284" and layout["ucas_bytes"]==58160
    assert layout["header_probe"]==dict(offset=7636,requested=432,actual=432,shortfall=0)
    p0,d0,t0=[Package(base[k]) for k in keys]
    assert slotclasses(p0)==[classes[1],classes[0],classes[2]]
    assert list(t0.body[30:33])==[21,15,18] and t0.h[1]==384
    assert ammo(t0)["first"]==[(24,12),(30,16),(26,14)]
    targets=[Package(s2/"zen"/classes[0]),Package(root/"fix2/inputs"/classes[1]),Package(root/"overhaul/inputs"/classes[2])]
    original_rows=store(base_h)
    # Confirm all six original mode references and sockets once, then constrain the delta.
    ob.p0,ob.ids,ob.models=p0,[21,15,18],[models[1],models[0],models[2]]
    mode_ref=ob.inspect_modes(p0,d0)

def blob_start(x,i):
    off,length=struct.unpack_from("<QQ",x.d,x.h[8]+72*i)
    at=x.h[1]+off
    assert x.d[at:at+length]==x.exports[i][1]
    return at

def make():
    # Select existing class imports in the opposite order, keeping SOC_Swp_1/2 in place.
    p,d,t=map(bytearray,(p0.d,d0.d,t0.d))
    idx,=[i for i,(n,z) in enumerate(p0.exports) if n=="PlayerWeaponActivator"]
    pa=blob_start(p0,idx)
    for j,n in enumerate((-15,-16,-17)):
        key=f"SOC_Swp_{j+1}\0".encode()
        assert p[pa+22+j*20:pa+42+j*20]==b"\0\5"+struct.pack("<ii",n,len(key))+key
    struct.pack_into("<i",p,pa+24,-16)
    struct.pack_into("<i",p,pa+44,-15)
    # Swap only the two FSoftObjectPath name pairs. Do not swap racks or transforms.
    ca=blob_start(d0,1)
    assert struct.unpack_from("<4I",d,ca+240)==(11,0,36,0) and struct.unpack_from("<4I",d,ca+286)==(13,0,38,0)
    d[ca+240:ca+256],d[ca+286:ca+302]=d[ca+286:ca+302],d[ca+240:ca+256]
    t[414],t[415]=t[415],t[414]
    t[1389:1397],t[1399:1407]=t[1399:1407],t[1389:1397]
    return {pc:bytes(p),dc:bytes(d),tc:bytes(t)}

def check(data):
    assert set(data)==set(keys)
    p,d,t=[Package(data[k]) for k in keys]
    assert diff(p0.d,p.d)==[[16021,241,240],[16041,240,241]]
    assert diff(d0.d,d.d)==[[6788,11,13],[6796,36,38],[6834,13,11],[6842,38,36]]
    assert diff(t0.d,t.d)==[[414,21,15],[415,15,21],[1389,24,30],[1393,12,16],[1399,30,24],[1403,16,12]]
    assert p.h[8]-p.h[7]==183*8 and len(p.exports)==45
    assert slotclasses(p)==classes and list(t.body[30:33])==ids
    a=ammo(t)
    assert a["first"]==counts and a["other_rows"]==ammo(t0)["other_rows"]
    assert a["tail_sha256"]==ammo(t0)["tail_sha256"]
    activator=dict(p.exports)["PlayerWeaponActivator"]
    c=d.exports[1][1]
    report=[]
    for j,(w,group,pos) in enumerate(zip(targets,[ob.group[1],ob.group[0],ob.group[2]],(240,286,352))):
        at=activator.index(f"SOC_Swp_{j+1}\0".encode())-8
        actual=struct.unpack_from("<i",activator,at)[0]
        assert actual==-group[0] and p.resolve(actual)==(w.path,pub(w,0))
        assert p.resolve(-group[1])==(w.path,pub(w,1))
        refs={pub(w,k):tag for k,(tag,_) in enumerate(w.exports) if int(pub(w,k),16)}
        assert {p.resolve(-n) for n in group}=={(w.path,h) for h in refs} and len(refs)==10
        assert d.fname(c,pos)==w.resolve(-34)[0] and d.fname(c,pos+8)==models[j]
        report.append(dict(slot=j+1,ref=actual,weapon=w.path,id=t.body[30+j],model=d.fname(c,pos+8),
                           ammo=a["first"][j],imports=[dict(ref=-n,hash=p.resolve(-n)[1],role=refs[p.resolve(-n)[1]]) for n in group]))
    assert d.fname(c,306)==d0.fname(c,306) and d.fname(c,372)==d0.fname(c,372)
    # The complete SWP component data and selector bytes must remain identical.
    modes={}
    for k,v in mode_ref.items():
        slots=[item["slot"] for item in v["weapons"]]
        modes[k]=dict(component_inferred=v["inferred_component"],socket_count=len(v["sockets"]),
                      slots=slots,order=[classes[j-1] for j in slots],model=[models[j-1] for j in slots],
                      table_values=[counts[j-1][int(len(slots)==2)] for j in slots])
    assert len(modes)==6 and sum(v["socket_count"] for v in modes.values())==56
    summary={}
    for key,x,x0 in zip(keys,(p,d,t),(p0,d0,t0)):
        assert x.h==x0.h and x.d[:x.h[1]]==x0.d[:x0.h[1]]
        pid=package_id(x.path)
        assert struct.pack("<Q",pid).hex()+"00000001"==key
        assert original_rows[pid]==list(map(package_id,x.deps))
        assert manifest["chunk_paths"][key]=="../../../Live/Content/"+x.path[6:]+".uasset"
        summary[key]=dict(package=x.path,fix2=sha(x0.d),fix3=sha(x.d),byte_diff=diff(x0.d,x.d),
                          zen_header_unchanged=True,dependency_count=len(x.deps))
    assert sorted(map(len,original_rows.values()))==[0,7,31]
    return original_rows,dict(build=26581806,base=fix2sha,slots=report,packages=summary,
                             modes=modes,other_30_rows_unchanged=True,unlock_verified=False)

def pack(data,rows):
    # Retoc uses the chosen exact filename to determine the ID. Physical order is restored separately.
    setup(build)
    raw=build/"raw"
    write_raw(raw,data,manifest)
    for folder in ("seed","packed",name):(build/folder).mkdir()
    seed=build/"seed"/(name+".utoc")
    io.run("pack-raw",raw,seed)
    ident=seed.read_bytes()[56:64]
    assert ident.hex()=="8b05d1e001cea068" and ident!=base_h[8:16]
    cid=ident.hex()+"00000006"
    # No package or external dependency changes relative to Fix2.
    hdr=base_h[:8]+ident+base_h[16:]
    assert len(hdr)==424 and store(hdr)==rows
    (raw/"chunks"/cid).write_bytes(hdr)
    packed=build/"packed"/(name+".utoc")
    io.run("pack-raw",raw,packed)
    assert io.run("verify",packed).strip()=="verified"
    src=checks/"Fix2-ZIP"
    oldtoc=(src/(previous+".utoc")).read_bytes()
    oldcas=(src/(previous+".ucas")).read_bytes()
    toc=packed.read_bytes()
    cas=packed.with_suffix(".ucas").read_bytes()
    assert len(toc)==len(oldtoc)==911 and toc[:56]==oldtoc[:56] and toc[56:64]==ident and toc[64:144]==oldtoc[64:144]
    assert toc[16]==6 and toc[80]==8 and toc[84:88]==toc[96:100]==bytes(4)
    assert struct.unpack_from("<5I",toc,20)==(144,4,4,12,0) and len(cas)==58144
    order=[dc,cid,tc,pc]
    blocks={**data,cid:hdr}
    generated=[toc[144+i*12:156+i*12].hex() for i in range(4)]
    assert sorted(generated)==sorted(order)
    assert cas==b"".join(blocks[k] for k in generated)
    # UTOC v6, no perfect hash table. Keep directory, block offsets and lengths from Fix2.
    # Pair each NEW chunk with its own 33-byte hash record from the actual retoc output.
    assert [len(blocks[k]) for k in order]==[7636,424,32082,18002]
    metadata={k:toc[779+33*i:812+33*i] for i,k in enumerate(generated)}
    stable=toc[:144]+bytes.fromhex("".join(order))+oldtoc[192:779]+b"".join(metadata[k] for k in order)
    assert len(stable)==911
    assert oldcas[-16:]==bytes(16)
    content=b"".join(blocks[k] for k in order)+bytes(16)
    assert len(content)==len(oldcas)==58160 and content[8474:8477]==bytes(ids)
    assert content[7636:8060]==hdr and len(content[7636:7636+432])==432
    bundle=build/name
    (bundle/(name+".utoc")).write_bytes(stable)
    (bundle/(name+".ucas")).write_bytes(content)
    shutil.copyfile(src/(previous+".pak"),bundle/(name+".pak"))
    assert io.run("verify",bundle/(name+".utoc")).strip()=="verified"
    return bundle,hdr

def release_zip(bundle,blocks,hdr,rows,report):
    # Build ZIP outside the actual loader. Copy no donor or shared blueprint into it.
    stage=build/"zip"
    shutil.copytree(bundle,stage/name)
    files=[name+"/"+name+ext for ext in exts]
    for doc in docs:shutil.copyfile(home/"source"/doc,stage/doc)
    entries=files+docs
    ob.put_text(stage/"FILES.sha256",ob.sums([stage/x for x in entries],stage))
    entries.append("FILES.sha256")
    archive=stage/(name+"_Build26581806.zip")
    with zipfile.ZipFile(archive,"x") as z:
        for rel in entries:
            zi=zipfile.ZipInfo(rel,(2026,12,13,0,0,0))
            zi.create_system=0
            zi.external_attr=32
            z.writestr(zi,(stage/rel).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    ob.put_text(stage/"SHA256SUMS.txt",ob.sums([archive]+[stage/x for x in entries],stage))
    shutil.copytree(stage,release)
    zipfile_out=release/archive.name
    assert io.inventory(release)==io.inventory(stage)
    with zipfile.ZipFile(zipfile_out) as z:
        assert z.testzip() is None and z.namelist()==entries
        for entry in entries: assert z.read(entry)==(release/entry).read_bytes()
        for line in z.read("FILES.sha256").decode().splitlines():
            h,k=line.split("  ",1)
            assert h==sha(z.read(k))
    for line in (release/"SHA256SUMS.txt").read_text().splitlines():
        h,k=line.split("  ",1)
        assert h==digest(release/k)
    final=checks/"from-zip"
    unpack(final,release,name,digest(archive))
    data,hd,m=read(final)
    assert data==blocks and hd==hdr and m==manifest and store(hd)==rows
    assert check(data)==(rows,report)
    final_layout=record_layout(final)
    assert final_layout["header_probe"]==layout["header_probe"]
    assert final_layout["container_id"]=="68a0ce01e0d1058b"
    assert final_layout["ucas_bytes"]==58160 and final_layout["dt"]["ids"]==ids
    assert final_layout["dt"]["ucas_offset_of_ids"]==8474
    cas=final/(name+".ucas")
    assert cas.read_bytes()[-16:]==bytes(16)
    assert (final/(name+".utoc")).read_bytes()[192:779]==(checks/"Fix2-ZIP"/(previous+".utoc")).read_bytes()[192:779]
    env=os.environ.copy()
    for k in "TEMP TMP TMPDIR USERPROFILE HOME LOCALAPPDATA APPDATA XDG_CACHE_HOME".split():env[k]=str(build/"cache")
    direct={}
    with cas.open("rb") as f:
        for label,row in final_layout["blocks"].items():
            for k in ("offset","size","rounded16"):assert row[k]==layout["blocks"][label][k]
            assert row["shortfall"]==0
            f.seek(row["offset"])
            b=f.read(row["rounded16"])
            assert len(b)==row["rounded16"] and sha(b[:row["size"]])==row["sha256"]
            r=subprocess.run([s2/"tools/retoc.exe","get",final/(name+".utoc"),row["chunk"]],cwd=final,env=env,capture_output=True)
            assert r.returncode==0 and r.stdout==b[:row["size"]]==(final/"read/chunks"/row["chunk"]).read_bytes()
            direct[label]=sha(r.stdout)
    save(checks/"comparison.json",dict(fix2=layout,fix3=final_layout,zip_sha256=digest(zipfile_out),
         crc=True,entries=entries,retoc_get_sha256=direct,tail_padding=16,source="release ZIP",in_game="pending"))
    save(checks/"changes.json",report)
    print(zipfile_out.relative_to(root).as_posix(),digest(zipfile_out))
    print("IDs",ids,"pairs",counts,"header read",final_layout["header_probe"],"retoc get",len(direct))

def main():
    global build,checks,release
    out=home
    if any((out/x).exists() for x in ("build","checks","release")):
        out=next(home/"rebuilds"/f"{i:03d}" for i in range(1,10000) if not (home/"rebuilds"/f"{i:03d}").exists())
    build,checks,release=(out/x for x in ("build","checks","release"))
    checks.mkdir(parents=True)
    before=protected()
    save(checks/"protected.json",before)
    samples()
    data=make()
    rows,report=check(data)
    bundle,hdr=pack(data,rows)
    assert protected()==before
    release_zip(bundle,data,hdr,rows,report)
    assert protected()==before
    save(checks/"status.json",dict(protected_files=len(before),unchanged=True,static_checks=True,installed=False))
    print("Protected files unchanged",len(before))
if __name__=="__main__": main()
