import os, re, sys
p = "android/app/build.gradle"
s = open(p).read()
s = s.replace("        release {\n", "        release {\n            signingConfig signingConfigs.release\n", 1)
sc = '''    signingConfigs {
        release {
            storeFile file(System.getenv("CM_KEYSTORE_PATH"))
            storePassword System.getenv("CM_KEYSTORE_PASSWORD")
            keyAlias System.getenv("CM_KEY_ALIAS")
            keyPassword System.getenv("CM_KEY_PASSWORD")
        }
    }
'''
s = s.replace("    buildTypes {", sc + "    buildTypes {", 1)
s = re.sub(r"versionCode \d+", "versionCode " + os.environ.get("BUILD_NUMBER", "1"), s, count=1)
if "signingConfigs.release" not in s or "CM_KEYSTORE_PATH" not in s:
    sys.exit("build.gradle imzalama ayari eklenemedi")
open(p, "w").write(s)
print("build.gradle guncellendi")
