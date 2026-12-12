# Vérifie qu'un journal fabriqué par long-generer.py dit bien ce que dit long-verite.json. Usage : python3 -I verifier-journal.py journal.txt
import sys, re
L = open(sys.argv[1]).read().splitlines()
def compte(motif): return [i for i, l in enumerate(L) if re.search(motif, l)]
sp = compte(r"StreetPack' v1\.4\.2 disabled"); tw = compte(r"sp_turbo_twin")
assert len(sp) == 1 and len(tw) == 1, (sp, tw)
assert sp[0] < 40 and tw[0] < 50
s3 = compte(r"\(slot 3\)"); assert len(s3) == 1 and s3[0] > len(L) - 20, s3
assert "TurboComponent::ApplyBoost" in L[compte(r"#0 Kestrel")[0]]
temps = [int(re.search(r"GPU temperature (\d+)", l).group(1)) for l in L if "GPU temperature" in l]
assert temps[-1] == 81 and max(temps) < 87
assert "GPU device not removed" in L[-2]
print(f"OK {sys.argv[1]} : {len(L)} lignes, cause ligne {sp[0]+1} et {tw[0]+1}, plantage ligne {len(L)-8}, temp max {max(temps)} C")
