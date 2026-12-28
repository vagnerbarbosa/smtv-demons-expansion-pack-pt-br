#!/usr/bin/env python3
"""Inventário: compara tabela mod en vs pt oficial (mesmo caminho relativo).
Uso: parse_tabela.py <mod.uexp> <pt.uexp> [rotulo]
Imprime JSON com contagens. Entrada = hash FString + FString texto seguinte.
Placeholder: NOT USED*, *_ID_<n>, vazio, ??? tratado à parte.
"""
import re, struct, sys, json, collections
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+$|.*_NAME_\d+$|DUMMY)', re.I)
def parse(path):
    d = open(path,'rb').read(); out=[]; ok=True
    for m in PAT.finditer(d):
        if m.end()+4 > len(d): ok=False; break
        lf = struct.unpack_from('<i', d, m.end())[0]
        if lf==0 or abs(lf)>200000: ok=False; out.append(None); continue
        pay = abs(lf)*(2 if lf<0 else 1)
        end = m.end()+4+pay
        if end>len(d): ok=False; out.append(None); continue
        raw = d[m.end()+4:end-(2 if lf<0 else 1)]
        try: t = raw.decode('utf-16-le' if lf<0 else 'ascii')
        except Exception: t = raw.decode('utf-8','replace')
        out.append(t)
    return out, len(d), ok
def real(t):
    return t is not None and bool(t.strip()) and not PH.match(t.strip())
def main():
    modp, ptp = sys.argv[1], sys.argv[2]
    label = sys.argv[3] if len(sys.argv)>3 else modp
    mod, modsize, modok = parse(modp)
    try:
        pt, ptsize, ptok = parse(ptp)
    except FileNotFoundError:
        pt, ptsize, ptok = [], 0, False
    n = max(len(mod), len(pt))
    hole=[]; both=[]; ptonly=[]; changed=[]
    for i in range(n):
        m = mod[i] if i<len(mod) else None
        p = pt[i] if i<len(pt) else None
        if real(m) and not real(p): hole.append(i)
        elif real(m) and real(p):
            both.append(i)
            if m.strip()!=p.strip(): changed.append(i)
        elif real(p) and not real(m): ptonly.append(i)
    hole_chars = sum(len(mod[i]) for i in hole)
    hole_unique = len(set(mod[i] for i in hole))
    samples = [mod[i][:90].replace('\n',' / ') for i in hole[:4]]
    # duplicados no buraco
    print(json.dumps({
        'label':label,'mod_entries':len(mod),'pt_entries':len(pt),
        'mod_bytes':modsize,'pt_bytes':ptsize,'parse_ok':[modok,ptok],
        'mod_real':sum(real(t) for t in mod),'pt_real':sum(real(t) for t in pt),
        'hole_mod_only':len(hole),'hole_unique_texts':hole_unique,'hole_chars':hole_chars,
        'hole_idx_first':hole[:8],'hole_idx_last':hole[-8:] if hole else [],
        'both_real':len(both),'pt_only_real':len(ptonly),
        'samples_hole':samples,
    }, ensure_ascii=False))
if __name__=='__main__': main()
