from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: patch_nerdqaxepp.py SOURCE_DIRECTORY")

root = Path(sys.argv[1])
path = root / "main/boards/nerdqaxeplus2.cpp"
text = path.read_text(encoding="utf-8")

old_base = """    m_asicFrequencies = {500, 515, 525, 550, 575, 590, 600};
    m_asicVoltages = {1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200};
    m_defaultAsicFrequency = m_asicFrequency = 600;
    m_defaultAsicVoltageMillis = m_asicVoltageMillis = 1150; // default voltage
    m_absMaxAsicFrequency = 800;
    m_absMaxAsicVoltageMillis = 1400;"""

new_base = """    m_asicFrequencies = {500, 515, 525, 550, 575, 590, 600, 625, 650, 675, 700, 725,
                         750, 775, 800, 825, 850, 875, 900, 925, 950, 975, 1000};
    m_asicVoltages = {1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200, 1210,
                      1220, 1230, 1240, 1250, 1260, 1270, 1280, 1290, 1300, 1310,
                      1320, 1330, 1340, 1350};
    m_defaultAsicFrequency = m_asicFrequency = 600;
    m_defaultAsicVoltageMillis = m_asicVoltageMillis = 1150; // default voltage
    m_absMaxAsicFrequency = 1000;
    m_absMaxAsicVoltageMillis = 1350;"""

old_rev7 = """    m_asicVoltages = {1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200, 1210,
                      1220, 1230, 1240, 1250, 1260, 1270, 1280, 1290, 1300};"""

new_rev7 = """    m_asicVoltages = {1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200, 1210,
                      1220, 1230, 1240, 1250, 1260, 1270, 1280, 1290, 1300, 1310,
                      1320, 1330, 1340, 1350};"""

if text.count(old_base) != 1:
    raise SystemExit("Base NerdQAxe++ source did not match audited v1.1.0")
if text.count(old_rev7) != 1:
    raise SystemExit("Rev7 NerdQAxe++ source did not match audited v1.1.0")

text = text.replace(old_base, new_base, 1)
text = text.replace(old_rev7, new_rev7, 1)
path.write_text(text, encoding="utf-8")

if 'm_deviceModel = "NerdQAxe++"' not in text:
    raise SystemExit("NerdQAxe++ device identity is missing")
if 'm_asicModel = "BM1370"' not in text:
    raise SystemExit("BM1370 ASIC identity is missing")
if text.count("m_absMaxAsicFrequency = 1000") != 2:
    raise SystemExit("1000 MHz validation failed")
if text.count("m_absMaxAsicVoltageMillis = 1350") != 1:
    raise SystemExit("1350 mV validation failed")
