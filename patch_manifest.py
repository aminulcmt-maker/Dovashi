p = "android/app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
perm = '<uses-permission android:name="android.permission.RECORD_AUDIO" />\n    <uses-permission android:name="android.permission.INTERNET" />\n'
q = '<queries><intent><action android:name="android.speech.RecognitionService" /></intent></queries>\n    '
if "RECORD_AUDIO" not in s:
    s = s.replace("<application", perm + "    " + q + "<application", 1)
open(p, "w", encoding="utf-8").write(s)
print("manifest patched")
