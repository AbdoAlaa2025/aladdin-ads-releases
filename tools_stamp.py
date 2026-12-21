#!/usr/bin/env python3
"""يكتب lib/core/version.dart من pubspec.yaml — المصدر الوحيد لرقم النسخة.

السبب: التطبيق بيقرا رقم نسخته من ثابت في الكود (lib/core/version.dart)، والثابت
ده كان بيتكتب بالإيد فبيتأخر عن pubspec. النتيجة إن التطبيق فاكر نفسه على نسخة أقدم،
فبيعرض «فيه تحديث» على طول وبيعيد تنزيل نفس النسخة كل مرة (حصل فعلًا: 16 مقابل 17).

بيشتغل قبل كل بناء. ولو pubspec مش بصيغة X.Y.Z+N بيفشل البناء.
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
pub = (root / 'pubspec.yaml').read_text(encoding='utf-8')
m = re.search(r'^version:\s*([0-9][^+\s]*)\+([0-9]+)', pub, re.M)
if not m:
    sys.exit('pubspec.yaml: version is not in the form X.Y.Z+N')
name, code = m.group(1), int(m.group(2))

out = root / 'lib' / 'core' / 'version.dart'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(
    "/// رقم النسخة اللي التطبيق شايلها — بيتولّد من pubspec.yaml وقت البناء.\n"
    "/// متعدّلهوش بالإيد: البناء بيكتبه، وحارس النسخة بيفشل لو مش متطابق.\n"
    f"const String appVersion = '{name}';\n"
    f"const int appVersionCode = {code};\n",
    encoding='utf-8')
print(f'stamped lib/core/version.dart = {name} / {code}')
