from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: patch_nerdqx.py SOURCE_DIRECTORY")

root = Path(sys.argv[1])
path = root / "main/boards/nerdqx.cpp"
text = path.read_text(encoding="utf-8")

old_frequency_cap = """static int __attribute__((noinline))
decode_m_absMaxAsicFrequency(int imax) {
    int fourteen = (84/7) + (8/4);
    int ten      = ((27/9) + (8/4)) * 2;
    return (imax * fourteen) - ten;
}"""

new_frequency_cap = """static int __attribute__((noinline))
decode_m_absMaxAsicFrequency(int imax) {
    (void) imax;
    return 1250;
}"""

old_voltage_cap = """static int __attribute__((noinline))
decode_m_absMaxAsicVoltageMillis(int imax) {
    int Bv = (84/7) + (36/18);
    int Cv = (49/7);
    int Av = (85/5) - (9/9) + (8/8);
    return (imax * Bv) + (Cv * Bv) + Av;
}"""

new_voltage_cap = """static int __attribute__((noinline))
decode_m_absMaxAsicVoltageMillis(int imax) {
    (void) imax;
    return 1375;
}"""

old_frequency_list = """    m_asicFrequencies = {495, 500, 525, 550, 575, 600, 625, 650, 675, 700, 725, 750, 777, 800, 825, 850, 875, 900, 925, 950, 975, 1000};"""
new_frequency_list = """    m_asicFrequencies = {495, 500, 525, 550, 575, 600, 625, 650, 675, 700, 725, 750,
                         777, 800, 825, 850, 875, 900, 925, 950, 975, 1000, 1025, 1050,
                         1075, 1100, 1125, 1150, 1175, 1200, 1225, 1250};"""

old_voltage_list = """    m_asicVoltages   = {1085, 1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200, 1220, 1230, 1240, 1250, 1260, 1270, 1280, 1290, 1300, 1310, 1320, 1330, 1340, 1350};"""
new_voltage_list = """    m_asicVoltages   = {1085, 1120, 1130, 1140, 1150, 1160, 1170, 1180, 1190, 1200,
                        1220, 1230, 1240, 1250, 1260, 1270, 1280, 1290, 1300, 1310,
                        1320, 1330, 1340, 1350, 1360, 1370, 1375};"""

replacements = [
    (old_frequency_cap, new_frequency_cap, "frequency cap"),
    (old_voltage_cap, new_voltage_cap, "voltage cap"),
    (old_frequency_list, new_frequency_list, "frequency list"),
    (old_voltage_list, new_voltage_list, "voltage list"),
]
for old, new, label in replacements:
    if text.count(old) != 1:
        raise SystemExit(f"NerdQX {label} did not match audited v1.1.0")
    text = text.replace(old, new, 1)

path.write_text(text, encoding="utf-8")

required = [
    'm_deviceModel = "NerdQX"',
    'm_asicModel = "BM1370"',
    'return 1250;',
    'return 1375;',
    'm_defaultAsicFrequency = m_asicFrequency = 777',
    'm_defaultAsicVoltageMillis = m_asicVoltageMillis = 1200',
    'm_absMaxAsicVoltageMillis = 1150',
    'm_absMaxAsicFrequency = 495',
    '1225, 1250};',
    '1360, 1370, 1375};',
]
for marker in required:
    if marker not in text:
        raise SystemExit(f"Required NerdQX marker missing: {marker}")
