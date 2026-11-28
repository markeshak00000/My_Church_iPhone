#!/usr/bin/env python3
# Generate native launcher icons and set the display name/version.
from pathlib import Path
from PIL import Image
import json, sys, re, plistlib
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"assets"/"icon-source.png"
if not SOURCE.exists(): raise SystemExit("Missing assets/icon-source.png")
icon=Image.open(SOURCE).convert("RGBA")
platform=(sys.argv[1] if len(sys.argv)>1 else "all").lower()

def save_android():
    res=ROOT/"android"/"app"/"src"/"main"/"res"
    if not res.exists(): raise SystemExit("Android platform missing; run npx cap add android first")
    sizes={"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
    for density,size in sizes.items():
        folder=res/f"mipmap-{density}"; folder.mkdir(parents=True,exist_ok=True)
        icon.resize((size,size),Image.Resampling.LANCZOS).save(folder/"ic_launcher.png")
        icon.resize((size,size),Image.Resampling.LANCZOS).save(folder/"ic_launcher_round.png")
        canvas=Image.new("RGBA",(size*3,size*3),(0,0,0,0))
        art=icon.resize((int(size*2.0),int(size*2.0)),Image.Resampling.LANCZOS)
        canvas.alpha_composite(art,((canvas.width-art.width)//2,(canvas.height-art.height)//2))
        canvas.save(folder/"ic_launcher_foreground.png")
    anydpi=res/"mipmap-anydpi-v26"; anydpi.mkdir(parents=True,exist_ok=True)
    adaptive='<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_launcher_background"/><foreground android:drawable="@mipmap/ic_launcher_foreground"/></adaptive-icon>\n'
    (anydpi/"ic_launcher.xml").write_text(adaptive,encoding="utf-8")
    (anydpi/"ic_launcher_round.xml").write_text(adaptive,encoding="utf-8")
    values=res/"values"; values.mkdir(parents=True,exist_ok=True)
    (values/"ic_launcher_background.xml").write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#050B24</color></resources>\n',encoding="utf-8")
    strings=values/"strings.xml"
    if strings.exists():
        data=strings.read_text(encoding="utf-8")
        if 'name="app_name"' in data:
            data=re.sub(r'(<string\s+name="app_name">).*?(</string>)',r'\g<1>My Church\g<2>',data,count=1)
        else: data=data.replace("</resources>",'    <string name="app_name">My Church</string>\n</resources>')
        strings.write_text(data,encoding="utf-8")
    gradle=ROOT/"android"/"app"/"build.gradle"
    if gradle.exists():
        data=gradle.read_text(encoding="utf-8")
        data=re.sub(r'versionCode\s+\d+', 'versionCode 6', data, count=1)
        data=re.sub(r'versionName\s+["\'][^"\']+["\']', 'versionName "6.0.0"', data, count=1)
        gradle.write_text(data,encoding="utf-8")
    print("Android icon, display name and version resources generated")

def save_ios():
    app=ROOT/"ios"/"App"/"App"
    assets=app/"Assets.xcassets"
    if not assets.exists(): raise SystemExit("iOS platform missing; run npx cap add ios first")
    folder=assets/"AppIcon.appiconset"; folder.mkdir(parents=True,exist_ok=True)
    entries=[]
    specs=[
      ("iphone","20x20","2x",40),("iphone","20x20","3x",60),
      ("iphone","29x29","2x",58),("iphone","29x29","3x",87),
      ("iphone","40x40","2x",80),("iphone","40x40","3x",120),
      ("iphone","60x60","2x",120),("iphone","60x60","3x",180),
      ("ipad","20x20","1x",20),("ipad","20x20","2x",40),
      ("ipad","29x29","1x",29),("ipad","29x29","2x",58),
      ("ipad","40x40","1x",40),("ipad","40x40","2x",80),
      ("ipad","76x76","1x",76),("ipad","76x76","2x",152),
      ("ipad","83.5x83.5","2x",167),("ios-marketing","1024x1024","1x",1024)
    ]
    for idiom,size,scale,pixels in specs:
        filename=f"icon-{idiom}-{size.replace('x','_')}-{scale.replace('x','')}.png"
        # App Store icons must be opaque; flatten onto the brand navy.
        resized=icon.resize((pixels,pixels),Image.Resampling.LANCZOS)
        bg=Image.new("RGB",(pixels,pixels),(5,11,36))
        bg.paste(resized,mask=resized.getchannel("A"))
        bg.save(folder/filename,"PNG")
        entries.append({"filename":filename,"idiom":idiom,"scale":scale,"size":size})
    (folder/"Contents.json").write_text(json.dumps({"images":entries,"info":{"author":"xcode","version":1}},indent=2),encoding="utf-8")
    plist=app/"Info.plist"
    if plist.exists():
        with plist.open("rb") as f: info=plistlib.load(f)
        info["CFBundleDisplayName"]="My Church"
        with plist.open("wb") as f: plistlib.dump(info,f)
    pbx=ROOT/"ios"/"App"/"App.xcodeproj"/"project.pbxproj"
    if pbx.exists():
        data=pbx.read_text(encoding="utf-8")
        data=re.sub(r'MARKETING_VERSION\s*=\s*[^;]+;', 'MARKETING_VERSION = 6.0.0;', data)
        data=re.sub(r'CURRENT_PROJECT_VERSION\s*=\s*[^;]+;', 'CURRENT_PROJECT_VERSION = 6;', data)
        pbx.write_text(data,encoding="utf-8")
    print("iOS icon, display name and version resources generated")

if platform in ("android","all"): save_android()
if platform in ("ios","all"): save_ios()
