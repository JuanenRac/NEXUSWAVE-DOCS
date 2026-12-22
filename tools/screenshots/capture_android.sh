#!/usr/bin/env bash
# NEXUSWAVE - takes the picture of an Android app running on an emulator. Copyright (C) 2026 JuanenRac (Electro Hobby 3D)
# <electrohobby3d@gmail.com>. GPL-3.0-or-later.
#
# capture_android.sh APK SYSTEM_IMAGE DEVICE OUTPUT.png   (Linux with KVM and the Android SDK in ANDROID_HOME)
set -euo pipefail
apk=$1 image=$2 device=$3 output=$4
tools="$ANDROID_HOME/cmdline-tools/latest/bin"
adb="$ANDROID_HOME/platform-tools/adb"
yes | "$tools/sdkmanager" "platform-tools" "emulator" "$image" > /dev/null || true
# avdmanager and the emulator must look for the virtual device in the same place.
export ANDROID_AVD_HOME="$HOME/.android/avd"
mkdir -p "$ANDROID_AVD_HOME"
echo no | "$tools/avdmanager" create avd --force --name pictures --package "$image" --device "$device"
"$ANDROID_HOME/emulator/emulator" -avd pictures -no-window -no-audio -no-boot-anim -no-snapshot -gpu swiftshader_indirect > emulator.log 2>&1 &
emulator=$!
trap 'code=$?; [ "$code" = 0 ] || tail -n 40 emulator.log; "$adb" emu kill > /dev/null 2>&1 || kill "$emulator" 2> /dev/null || true' EXIT
timeout 300 "$adb" wait-for-device
timeout 420 bash -c "until [ \"\$($adb shell getprop sys.boot_completed | tr -d '\r')\" = 1 ]; do sleep 5; done"
sleep 30
"$adb" install -r "$apk"
package=es.electrohobby3d.nexuswave
activity=$("$adb" shell cmd package resolve-activity --brief "$package" | tail -n 1 | tr -d '\r')
# A dialog of the system over the app would not be a picture of the app: try again, and fail rather than photograph it.
for attempt in 1 2 3 4; do
  "$adb" shell am start -W -n "$activity"
  sleep 20
  focus=$("$adb" shell dumpsys window | grep mCurrentFocus || true)
  case "$focus" in *"$package"*) break ;; esac
  echo "attempt $attempt: the app is not in front: $focus"
  [ "$attempt" != 4 ] || exit 1
  "$adb" shell input keyevent KEYCODE_BACK
done
mkdir -p "$(dirname "$output")"
"$adb" exec-out screencap -p > "$output"
test -s "$output"
