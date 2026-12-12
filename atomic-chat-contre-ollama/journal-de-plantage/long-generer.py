# Épreuve long de la vidéo 15 (thème tiré le 11/12/2026 : « journal de plantage à diagnostiquer »).
# Fabrique le journal fictif d'un jeu de course inventé (Kestrel Drift, moteur Halcyon) qui plante au départ d'une
# course, en plusieurs longueurs (paliers). La cause est écrite tôt dans le journal, le plantage à la fin ; entre les
# deux, une longue session de jeu qui marche, avec des fausses pistes (carte qui chauffe, mémoire vidéo pleine, cache
# de shaders, casque audio). Plus le palier est long, plus la session est longue : la cause s'éloigne du plantage.
# Usage : python3 -I long-generer.py MINUTES_DE_JEU sortie.txt   (graine fixe : même entrée, même journal)
import random, sys, datetime

minutes = int(sys.argv[1]); sortie = sys.argv[2]
R = random.Random(15)
t = datetime.datetime(2027, 3, 14, 20, 41, 7, 120000)
L = []

def log(niveau, module, texte, pas=(0.01, 0.4)):
    global t
    t += datetime.timedelta(seconds=R.uniform(*pas))
    L.append(f"[{t:%Y-%m-%d %H:%M:%S}.{t.microsecond // 1000:03d}][{niveau:<5}][{module}] {texte}")

# Démarrage
log("INFO", "Core", "Kestrel Drift 1.9.0 (build 41877, Halcyon Engine 4.2.3) starting")
log("INFO", "Core", "Command line: -dx12 -skipintro")
log("INFO", "Core", "OS: Windows 11 Pro 24H2 (26100.4061), locale fr-FR")
log("INFO", "Core", "CPU: AMD Ryzen 5 5600X 6-Core Processor (12 threads), 32 GB RAM")
log("INFO", "Render", "Adapter 0: NVIDIA GeForce RTX 3060 (12288 MB), driver 595.112")
log("INFO", "Render", "Adapter 1: Microsoft Basic Render Driver (ignored)")
log("INFO", "Render", "D3D12 device created, feature level 12_2, ReBAR on")
log("WARN", "Render", "Driver version changed since last run (595.97 -> 595.112): shader cache invalidated, rebuilding")
log("INFO", "Render", "Display 2560x1440 @ 144 Hz, mode borderless, VRR on")
log("INFO", "Render", "Preset: High, DLSS Quality, ray-traced reflections off")
log("INFO", "Audio", "Output device: Speakers (Realtek USB Audio), 48000 Hz, 2 channels")
log("INFO", "Input", "Controller detected: Xbox Wireless Controller (XInput slot 0)")
log("INFO", "Input", "Wheel detected: none")
log("INFO", "Net", "Online services: connected (region eu-west), latency 31 ms")
log("INFO", "Patch", "Game updated 1.8.4 -> 1.9.0 on 2027-03-14 18:12 (patch notes: new tyre model, turbo rework)")
log("INFO", "Mods", "Scanning mods folder: 4 packages found")
log("INFO", "Mods", "Package 'LiveryCollection' v3.0.1 loaded (412 assets)")
log("INFO", "Mods", "Package 'NightCityLights' v1.2.0 loaded (88 assets)")
log("WARN", "Mods", "Package 'StreetPack' v1.4.2 disabled: built for game 1.8.x, incompatible with 1.9.0 (turbo rework). Its 236 assets are not loaded")
log("INFO", "Mods", "Package 'FrenchCommentary' v2.1.0 loaded (1290 assets)")
log("INFO", "Mods", "3 of 4 packages active")
for i in range(18):
    log("INFO", "Shader", f"Compiling pipeline batch {i + 1}/18 ({R.randint(180, 260)} pipelines) in {R.randint(900, 2600)} ms")
log("INFO", "Shader", "Pipeline cache rebuilt: 4021 pipelines, 1.9 GB on disk")
log("INFO", "Save", "Profile 'Pilote_Kestrel' loaded (play time 61 h 12 min)")
log("INFO", "Save", "Garage slot 1: 'Civic de base' (stock parts) OK")
log("INFO", "Save", "Garage slot 2: 'GT86 piste' (14 parts) OK")
log("WARN", "Save", "Garage slot 3: 'Ma Supra' references part 'sp_turbo_twin' (package StreetPack) which is not loaded; keeping reference, part will resolve on first use")
log("INFO", "Save", "Garage slot 4: empty")
log("INFO", "UI", "Main menu ready (load time 48.2 s)")

pistes = ["Port de Valmer", "Col du Sénac", "Docks de Narvik", "Boucle de Thalès", "Autoroute 9 de nuit", "Quartier Ostrova"]
voitures = [("Civic de base", 1), ("GT86 piste", 2)]

def course(piste, voiture, slot, tours):
    log("INFO", "Race", f"Loading track '{piste}' (weather: {R.choice(['clear', 'rain', 'night clear', 'fog'])})", (1, 3))
    log("INFO", "Stream", f"Track streaming done: {R.randint(2400, 3900)} MB, {R.randint(3, 9)}.{R.randint(0, 9)} s")
    log("INFO", "Race", f"Vehicle '{voiture}' (slot {slot}) spawned, all parts resolved")
    log("INFO", "Race", "Race start")
    for tour in range(1, tours + 1):
        for _ in range(R.randint(3, 6)):
            x = R.random()
            if x < 0.25:
                log("INFO", "Stream", f"Streaming sector {R.randint(10, 99)}: {R.randint(40, 380)} MB in {R.randint(80, 900)} ms", (8, 25))
            elif x < 0.40:
                b = R.randint(11080, 11420)
                log("WARN", "Render", f"VRAM budget exceeded: {b} MB used of 11264 MB budget, lowering texture mip bias by 1", (8, 25))
            elif x < 0.52:
                log("INFO", "Perf", f"Frame time avg {R.uniform(7.1, 9.8):.1f} ms ({R.randint(102, 139)} fps), 1% low {R.randint(71, 94)} fps", (8, 25))
            elif x < 0.62:
                g = R.randint(76, 84)
                log("WARN" if g >= 82 else "INFO", "Thermal", f"GPU temperature {g} C (throttle threshold 87 C), fan {R.randint(55, 78)} %", (8, 25))
            elif x < 0.70:
                log("INFO", "Audio", f"Voice line 'commentary_{R.randint(100, 999)}' played (FrenchCommentary)", (8, 25))
            elif x < 0.78:
                log("INFO", "AI", f"Opponent '{R.choice(['Rook', 'Vasquez', 'Ilse', 'Moreau', 'Tanaka', 'Okafor'])}' overtook player", (8, 25))
            elif x < 0.85:
                log("WARN", "Physics", f"Tyre contact solver substeps raised to {R.choice([6, 8])} for one frame", (8, 25))
            elif x < 0.92:
                log("INFO", "Net", f"Ghost data uploaded ({R.randint(12, 60)} KB)", (8, 25))
            else:
                log("INFO", "Shader", f"Late pipeline compile ({R.randint(3, 40)} ms hitch)", (8, 25))
        log("INFO", "Race", f"Lap {tour}/{tours}: {R.randint(1, 2)}:{R.randint(0, 59):02d}.{R.randint(0, 999):03d}")
    log("INFO", "Race", f"Race finished, position {R.randint(1, 6)}/8")
    log("INFO", "Save", "Autosave OK (profile 'Pilote_Kestrel')", (1, 4))
    log("INFO", "UI", "Back to garage", (2, 6))

# Session qui marche (avec les voitures des emplacements 1 et 2) jusqu'à la durée demandée
debut = t
casque = False
while (t - debut).total_seconds() < minutes * 60:
    v, s = R.choice(voitures)
    course(R.choice(pistes), v, s, R.randint(2, 4))
    if not casque and (t - debut).total_seconds() > minutes * 30:
        log("WARN", "Audio", "Default output device changed: Headset (Arctis Nova 7) 48000 Hz; audio graph rebuilt, 120 ms dropout", (5, 15))
        casque = True
    if R.random() < 0.3:
        log("INFO", "UI", f"Photo mode screenshot saved ({R.randint(4, 9)}.{R.randint(0, 9)} MB)", (5, 30))

# Le plantage : course avec la voiture de l'emplacement 3
log("INFO", "UI", "Garage: player selected slot 3 'Ma Supra'", (5, 20))
log("INFO", "Race", "Loading track 'Col du Sénac' (weather: night clear)", (1, 3))
log("INFO", "Stream", "Track streaming done: 3312 MB, 5.8 s")
log("INFO", "Thermal", "GPU temperature 81 C (throttle threshold 87 C), fan 71 %")
log("INFO", "Race", "Vehicle 'Ma Supra' (slot 3) spawned")
log("INFO", "Race", "Race start")
log("INFO", "Physics", "Throttle input 1.00, gear 1, boost request on", (0.8, 1.0))
log("ERROR", "Core", "Unhandled exception: EXCEPTION_ACCESS_VIOLATION reading address 0x0000000000000048", (0.1, 0.3))
log("ERROR", "Core", "Thread: PhysicsWorker #2", (0, 0.001))
log("ERROR", "Core", "  #0 Kestrel.exe!TurboComponent::ApplyBoost(float) +0x2c", (0, 0.001))
log("ERROR", "Core", "  #1 Kestrel.exe!VehiclePhysics::UpdateEngine(VehicleState&) +0x1b7", (0, 0.001))
log("ERROR", "Core", "  #2 Kestrel.exe!VehiclePhysics::Step(float) +0x95", (0, 0.001))
log("ERROR", "Core", "  #3 Kestrel.exe!PhysicsWorker::Run() +0x61", (0, 0.001))
log("ERROR", "Core", "  #4 ntdll.dll!RtlUserThreadStart +0x21", (0, 0.001))
log("ERROR", "Core", "Last render frame OK (8.4 ms), GPU device not removed, VRAM 10912 MB of 11264 MB budget", (0, 0.001))
log("ERROR", "Core", "Crash dump written: crashes/kestrel_2027-03-14.dmp (412 MB). Game will now exit", (0, 0.002))
open(sortie, "w").write("\n".join(L) + "\n")
print(len(L), "lignes", len("\n".join(L)), "caractères")
