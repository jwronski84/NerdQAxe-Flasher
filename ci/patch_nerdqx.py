from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: patch_nerdqx.py SOURCE_DIRECTORY")

root = Path(sys.argv[1])
path = root / "main/boards/nerdqx.cpp"
text = path.read_text(encoding="utf-8")

old_frequency = """static int __attribute__((noinline))
decode_m_absMaxAsicFrequency(int imax) {
    int fourteen = (84/7) + (8/4);
    int ten      = ((27/9) + (8/4)) * 2;
    return (imax * fourteen) - ten;
}"""

new_frequency = """static int __attribute__((noinline))
decode_m_absMaxAsicFrequency(int imax) {
    (void) imax;
    return 1000;
}"""

old_voltage = """static int __attribute__((noinline))
decode_m_absMaxAsicVoltageMillis(int imax) {
    int Bv = (84/7) + (36/18);
    int Cv = (49/7);
    int Av = (85/5) - (9/9) + (8/8);
    return (imax * Bv) + (Cv * Bv) + Av;
}"""

new_voltage = """static int __attribute__((noinline))
decode_m_absMaxAsicVoltageMillis(int imax) {
    (void) imax;
    return 1350;
}"""

if text.count(old_frequency) != 1:
    raise SystemExit("NerdQX frequency-limit block did not match audited v1.1.0")
if text.count(old_voltage) != 1:
    raise SystemExit("NerdQX voltage-limit block did not match audited v1.1.0")

text = text.replace(old_frequency, new_frequency, 1)
text = text.replace(old_voltage, new_voltage, 1)
path.write_text(text, encoding="utf-8")

required = [
    'm_deviceModel = "NerdQX"',
    'm_asicModel = "BM1370"',
    'm_defaultAsicFrequency = m_asicFrequency = 777',
    'm_defaultAsicVoltageMillis = m_asicVoltageMillis = 1200',
    'm_absMaxAsicVoltageMillis = 1150',
    'm_absMaxAsicFrequency = 495',
    '1000};',
    '1350};',
]
for marker in required:
    if marker not in text:
        raise SystemExit(f"Required NerdQX identity/default/safety marker missing: {marker}")
