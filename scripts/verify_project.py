#!/usr/bin/env python3
"""Lightweight offline checks for the e Cricket Android/WebView project."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "app/src/main/assets/index.html"
MANIFEST = ROOT / "app/src/main/AndroidManifest.xml"
ACTIVITY = ROOT / "app/src/main/java/com/worldcricket/game/MainActivity.java"

errors = []
def require(condition, message):
    if not condition:
        errors.append(message)

html = HTML.read_text(encoding="utf-8")
require("<title>e Cricket" in html, "Game title missing from index.html")
require("type=\"module\"" in html, "Three.js module script missing")
require("function renderCareerBowlingLab(box)" in html, "Career Bowling Accuracy Challenge missing")
require("bowlingAccuracy" in html and "DELIVER BALL" in html, "Bowling challenge persistence or delivery controls missing")
require("outswing" in html and "inswing" in html and "seamDeflection" in html, "3D swing/seam bowling movement missing")
require("lateralCurve" in html and "SEAM MOVEMENT" in html, "Bowling flight feedback or lateral physics missing")
require("3D BOWLING PRACTICE" in html and "careerPracticeFlight" in html, "Player-controlled 3D bowling practice mode missing")
require("bowlingPractice" in html and "persistCareerSlots()" in html, "3D bowling practice career persistence missing")
require("careerPracticeFlight&&ball.visible" in html, "3D practice ball flight update loop missing")
require("career3dRelease" in html and "career3dAim" in html, "3D bowling release/aim controls missing")
require("practiceLandingX" in html and "aimError" in html, "3D bowling landing accuracy feedback missing")
require("RECENT 3D PRACTICE DELIVERIES" in html and "careerPracticeHistoryRefresh" in html, "3D practice history display missing")
require("practiceTargetX" in html and "rgba(140,255,176,.13)" in html and "practiceLandingX" in html and "#ff7b72" in html, "3D practice target/actual landing pitch-map markers missing")
require("DEVELOPING" in html and "ELITE" in html and "getCareerPracticeCoach" in html and "coachTier" in html and "COACH PROGRESS" in html, "Adaptive bowling coach progression missing")
require("function calculateCareerPracticeScore(" in html and "calculateCareerPracticeScore(careerPracticeChoices" in html, "Deterministic 3D practice scoring helper missing")
require("function calculateBattingTimingQuality(" in html and "calculateBattingTimingQuality(z,timingWindow" in html, "Deterministic batting timing/contact quality helper missing")
require("function calculateShotLaunch(" in html and "calculateShotLaunch(quality,shotDirection,shotType" in html, "Deterministic bat-ball launch helper missing")
require("function calculateFieldingChances(" in html and "calculateFieldingChances(fieldRating,careerFielderBonus" in html, "Deterministic fielding chance helper missing")
require("function calculateShotFlightStep(" in html and "calculateShotFlightStep(ballVel.x,ballVel.y,ballVel.z,dt,.005)" in html, "Deterministic shot-flight integration helper missing")
require("careerPracticePendingRelease" in html and "Ball released" in html, "Synchronized bowling run-up/release sequence missing")
require("function cancelCareer3DPractice" in html and "careerPracticePendingRelease=false" in html and "Practice paused because" in html, "Safe Career practice cancellation/reset helper missing")
require("footworkStart=0" in html[html.find("function cancelCareer3DPractice"):html.find("function getCareerPracticeCoach")], "Practice cancellation does not reset batter footwork state")
require("ball.position.set(0,.2,8.2)" in html[html.find("function cancelCareer3DPractice"):html.find("function getCareerPracticeCoach")], "Practice cancellation does not restore ball position")
require("cancelCareer3DPractice(" in html[html.find("function startInternationalSuperOver"):], "Super Over launch does not clean up Career practice state")
require("cancelCareer3DPractice(" in html[html.find("$('playInternationalMatch').addEventListener"):], "International match launch does not clean up Career practice state")
require("cancelCareer3DPractice(" in html[html.find("$('playCareerMatch').addEventListener"):], "Career match launch does not clean up Career practice state")
require((ROOT / "app/src/main/res/drawable/ic_launcher.xml").is_file(), "e Cricket launcher icon missing")
require(ACTIVITY.is_file(), "Android WebView MainActivity missing")
require((ROOT / "settings.gradle.kts").is_file(), "Gradle settings file missing")
require((ROOT / "app/build.gradle.kts").is_file(), "App Gradle build file missing")

try:
    ET.parse(MANIFEST)
except Exception as exc:
    errors.append(f"Android manifest XML invalid: {exc}")

match = re.search(r'<script type="module">(.*?)</script>', html, re.S)
require(match is not None, "Could not extract game JavaScript module")
if match and shutil.which("node"):
    temp = ROOT / ".verify-module.mjs"
    try:
        temp.write_text(match.group(1), encoding="utf-8")
        result = subprocess.run(["node", "--check", str(temp)], capture_output=True, text=True)
        if result.returncode:
            errors.append("JavaScript module syntax check failed: " + result.stderr.strip())
        helper_start = match.group(1).find("function calculateCareerPracticeScore(")
        helper_end = match.group(1).find("\nfunction calculateBattingTimingQuality", helper_start)
        batting_start = helper_end + 1 if helper_end >= 0 else -1
        batting_end = match.group(1).find("\nfunction getCareerPracticeCoach", batting_start)
        coach_start = batting_end + 1 if batting_end >= 0 else -1
        coach_end = match.group(1).find("\nfunction renderCareerBowlingLab", coach_start)
        flight_start = match.group(1).find("function calculateShotFlightStep(")
        flight_end = match.group(1).find("\nfunction calculateFieldingChances", flight_start)
        if helper_start < 0 or helper_end < 0 or batting_start < 0 or batting_end < 0 or coach_start < 0 or coach_end < 0 or flight_start < 0 or flight_end < 0:
            errors.append("Could not isolate practice scoring, batting timing and adaptive coach helpers")
        else:
            scoring = match.group(1)[helper_start:helper_end]
            batting = match.group(1)[batting_start:batting_end]
            coach = match.group(1)[coach_start:coach_end]
            flight = match.group(1)[flight_start:flight_end]
            harness = scoring + "\n" + batting + "\n" + coach + "\n".join([
                "const assert=(ok,msg)=>{if(!ok)throw new Error(msg)};",
                "let score=calculateCareerPracticeScore(['off','good','fast','seam'],['off','good','fast','seam'],.24,-4.05);assert(score.points===10,'perfect execution score');",
                "score=calculateCareerPracticeScore(['wide','short','slow','none'],['off','good','fast','seam'],.24,-4.05);assert(score.points===0,'all tactical choices missed');",
                "score=calculateCareerPracticeScore(['off','good','fast','seam'],['off','good','fast','seam'],2,-10);assert(score.points===8&&score.aimPenalty===2,'landing penalty capped at two');",
                "score=calculateCareerPracticeScore(['off','good','fast','seam'],['off','good','fast','seam'],.24,-4.05);assert(score.aimError===0&&score.lengthError===0,'exact landing target');",
                "score=calculateCareerPracticeScore(null,null,undefined,undefined);assert(Number.isFinite(score.points)&&score.points===0,'malformed scoring inputs stay finite');",
                "let timing=calculateBattingTimingQuality(-7.4,1,1,1,1,1,1);assert(timing===1,'ideal timing produces full contact quality');",
                "timing=calculateBattingTimingQuality(-11.2,1,1,1,1,1,1);assert(timing===0,'very early or late timing produces no contact');",
                "timing=calculateBattingTimingQuality(-7.4,1,1,1,1,1,.72);assert(timing===.72,'poor shot-line match reduces contact quality');",
                "timing=calculateBattingTimingQuality(-7.4,1,1,1,1,1,1,true,1.12);assert(timing===.6496,'defensive contact uses controlled multiplier');",
                "timing=calculateBattingTimingQuality(NaN,0,NaN,NaN,NaN,NaN,NaN);assert(Number.isFinite(timing)&&timing===1,'malformed batting inputs stay finite');",
                "let launch=calculateShotLaunch(1,'cover','loft',0);assert(launch.x===.72*.56&&launch.y===.38&&launch.z===.35&&launch.power===9,'perfect loft launch vectors and power');",
                "launch=calculateShotLaunch(.5,'leg','ground',.02);assert(launch.x<0&&launch.y===.045&&launch.power===6,'ground shot launch and directional impulse');",
                "launch=calculateShotLaunch(NaN,'unknown','unknown',99);assert(launch.x===.035&&launch.y===.16&&launch.z===.23&&launch.quality===0,'malformed launch values safely clamped');",
                "let step=calculateShotFlightStep(.4,.2,.8,1,.005);assert(step.dx===.4&&step.dy===.2&&step.dz===.8&&step.nextVY===.195,'shot flight preserves per-frame displacement and gravity');",
                "step=calculateShotFlightStep(.4,.2,.8,9,.005);assert(step.deltaFrames===2&&step.nextVY===.19,'shot flight clamps frame spikes');",
                "step=calculateShotFlightStep(NaN,NaN,NaN,NaN,NaN);assert(step.dx===0&&step.dy===0&&step.dz===0&&step.nextVY===0,'malformed flight inputs remain finite');",
                "let field=calculateFieldingChances(88,.1,4,3,false);assert(field.catchChance===.72&&field.canCatch&&field.runOutChance===Math.min(.65,.18+88/210),'fielding rating affects catch and run-out chances');",
                "field=calculateFieldingChances(80,.1,4,3,true);assert(field.catchChance===0&&field.canCatch===false&&field.runOutChance>0,'free hit suppresses dismissal chances');",
                "field=calculateFieldingChances(NaN,NaN,0,99,false);assert(field.catchChance>0&&field.runOutChance===0&&field.canCatch===false,'malformed fielding inputs remain safe');",
                "const make=(tier,score,n=5)=>({coachTier:tier,history:Array.from({length:n},()=>({points:score}))});",
                "let d=make('DEVELOPING',6);assert(getCareerPracticeCoach(d).tier==='PRO','DEVELOPING promotion');",
                "d=make('DEVELOPING',8);assert(getCareerPracticeCoach(d).tier==='ELITE','DEVELOPING direct ELITE promotion');",
                "d=make('PRO',8);assert(getCareerPracticeCoach(d).tier==='ELITE','PRO promotion');",
                "d=make('PRO',5.49);assert(getCareerPracticeCoach(d).tier==='DEVELOPING','PRO demotion');",
                "d=make('ELITE',7.49);assert(getCareerPracticeCoach(d).tier==='PRO','ELITE demotion');",
                "d={coachTier:'DEVELOPING',history:[{points:'bad'},{points:6},{points:8},{points:null},{points:4},{points:6}]};assert(getCareerPracticeCoach(d).count===4,'malformed scores ignored');",
                "d=make('DEVELOPING',10,4);assert(getCareerPracticeCoach(d).tier==='DEVELOPING','five valid samples required');",
                "console.log('PASS practice scoring, batting timing, shot launch, fielding and adaptive coach boundary tests');"
            ])
            testfile = ROOT / ".verify-coach.mjs"
            try:
                testfile.write_text(harness, encoding="utf-8")
                checked = subprocess.run(["node", str(testfile)], capture_output=True, text=True)
                if checked.returncode:
                    errors.append("Adaptive coach boundary tests failed: " + checked.stderr.strip())
                else:
                    print(checked.stdout.strip())
            finally:
                testfile.unlink(missing_ok=True)
    finally:
        temp.unlink(missing_ok=True)
elif not shutil.which("node"):
    print("WARN: Node.js unavailable; JavaScript syntax and coach boundary checks skipped.")

if errors:
    print("FAIL — e Cricket project checks")
    for error in errors:
        print(" -", error)
    sys.exit(1)
print("PASS — e Cricket project structure, manifest XML and available JavaScript syntax checks")
