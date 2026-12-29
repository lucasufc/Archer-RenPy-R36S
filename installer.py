from pathlib import Path
import os, sys, shutil, subprocess, hashlib, json, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
BASE=Path('/storage/renpy')
STATE=BASE/'installer-state'
CFG=Path('/storage/.config/archr/systems.cfg')
STOCK=Path('/usr/share/archr/systems.cfg')
THEME=Path('/storage/.config/archr-launcher/themes/0xMarduk-archr-theme-midnight-station')
ENTRY='''<system><name>renpy</name><fullname>Ren'Py</fullname><manufacturer>Ren'Py</manufacturer><release>2004</release><hardware>game engine</hardware><path>/storage/roms/renpy/Games</path><extension>.renpy</extension><command>/storage/renpy/launch.sh %ROM%</command><platform>pc</platform><theme>renpy</theme><emulators><emulator name="renpy"><cores><core default="true">renpy</core></cores></emulator></emulators></system>'''
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check():
    if os.geteuid()!=0 or os.uname().machine!='aarch64' or not Path('/storage/.config/archr').is_dir() or not Path('/dev/mali0').exists(): raise SystemExit('Requires root, ArchR ARM64 and Mali driver.')
    if subprocess.run(['pgrep','-x','renpy'],stdout=subprocess.DEVNULL).returncode==0: raise SystemExit('Close games first.')
def restore():
    records=json.loads((STATE/'manifest.json').read_text())
    for name, existed in reversed(records):
        p=Path(name); b=STATE/'backup'/name.lstrip('/')
        if p.is_dir(): shutil.rmtree(p)
        elif p.exists() or p.is_symlink(): p.unlink()
        if existed:
            p.parent.mkdir(parents=True,exist_ok=True)
            if b.is_dir(): shutil.copytree(b,p,symlinks=True)
            else: shutil.copy2(b,p,follow_symlinks=False)
    shutil.rmtree(STATE)
def install():
    if STATE.exists(): raise SystemExit('Already installed by this installer; uninstall first.')
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        if digest(ROOT/n)!=h: raise SystemExit('Checksum mismatch: '+n)
    source=CFG if CFG.exists() else STOCK
    if not source.is_file(): raise SystemExit('Cannot locate ArchR systems.cfg; no changes made.')
    xml=source.read_text(); tree=ET.fromstring(xml)
    if not any(s.findtext('name')=='renpy' for s in tree.iter('system')):
        closing='</'+tree.tag+'>'
        if xml.count(closing)!=1: raise SystemExit('Unsupported catalog format')
        xml=xml.replace(closing,ENTRY+'\n'+closing); ET.fromstring(xml)
    if shutil.disk_usage('/storage').free < 800*1024**2: raise SystemExit('Need at least 800 MiB free on /storage')
    for r in (ROOT/'runtime').iterdir():
        exe=next(r.glob('lib/*-linux-aarch64/renpy'))
        result=subprocess.run(['ldd',str(exe)],capture_output=True,text=True)
        if result.returncode or 'not found' in result.stdout or 'error' in result.stderr.lower(): raise SystemExit('Dependency check failed: '+result.stdout+result.stderr)
    STATE.mkdir(parents=True); records=[]
    def backup(p):
        if p.is_symlink(): raise RuntimeError('Refusing symlink destination: '+str(p))
        existed=p.exists(); b=STATE/'backup'/str(p).lstrip('/')
        if existed:
            b.parent.mkdir(parents=True,exist_ok=True)
            if p.is_dir(): shutil.copytree(p,b,symlinks=True)
            else: shutil.copy2(p,b)
        records.append((str(p),existed)); (STATE/'manifest.json').write_text(json.dumps(records))
    def put(src,p):
        backup(p); p.parent.mkdir(parents=True,exist_ok=True)
        if src.is_dir():
            if p.exists(): shutil.rmtree(p)
            shutil.copytree(src,p,symlinks=True)
        else: shutil.copy2(src,p)
    try:
        for r in (ROOT/'runtime').iterdir(): put(r,BASE/'runtime'/r.name)
        put(ROOT/'integration/launch.sh',BASE/'launch.sh')
        put(ROOT/'integration/start_renpy.sh',Path('/usr/bin/start_renpy.sh'))
        backup(CFG); CFG.parent.mkdir(parents=True,exist_ok=True); CFG.write_text(xml)
        if THEME.is_dir():
            for p in (ROOT/'themes/midnight').rglob('*'):
                if p.is_file(): put(p,THEME/p.relative_to(ROOT/'themes/midnight'))
        for p in (BASE/'config',Path('/storage/roms/renpy/Games'),Path('/storage/roms/renpy/Saves')): p.mkdir(parents=True,exist_ok=True)
        shutil.copy2(ROOT/'installer.py',STATE/'installer.py')
    except Exception:
        if records: restore()
        else: shutil.rmtree(STATE)
        raise
    print('INSTALL_OK. Reboot ArchR.')
check()
if sys.argv[1]=='install': install()
elif sys.argv[1]=='uninstall':
    if not STATE.exists(): raise SystemExit('No installer state found.')
    if '--confirm' not in sys.argv: raise SystemExit('Uninstall restores pre-install files, including catalog and theme files; later edits to those files will be lost. Run again with --confirm. Games and saves are preserved.')
    restore(); print('UNINSTALL_OK')
