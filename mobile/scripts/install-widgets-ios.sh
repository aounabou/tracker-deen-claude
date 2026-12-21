#!/usr/bin/env bash
# À lancer après `npx cap add ios` : copie les fichiers Swift des widgets et branche le plugin.
set -e
cd "$(dirname "$0")/.."
[ -d ios/App/App ] || { echo "Lance d'abord : npx cap add ios"; exit 1; }
cp native/ios/App/WidgetBridgePlugin.swift native/ios/App/MainViewController.swift ios/App/App/
cp native/ios/App/App.entitlements ios/App/App/App.entitlements
mkdir -p ios/App/TDWidgets && cp native/ios/Widgets/TDWidgets.swift native/ios/Widgets/TDWidgets.entitlements ios/App/TDWidgets/
SB=ios/App/App/Base.lproj/Main.storyboard
if [ -f "$SB" ]; then
  sed -i '' 's/customClass="CAPBridgeViewController"/customClass="MainViewController" customModule="App" customModuleProvider="target"/' "$SB" 2>/dev/null || sed -i 's/customClass="CAPBridgeViewController"/customClass="MainViewController" customModule="App" customModuleProvider="target"/' "$SB"
fi
echo "Fichiers copiés. Reste 2 minutes dans Xcode : voir docs/WIDGETS.md"
