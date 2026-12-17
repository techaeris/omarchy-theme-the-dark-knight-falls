// The Dark Knight Falls — Asymmetric Bottom-Left Gotham Noir Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left to align cleanly with the offset typography column of
// even Gotham Noir plates, keeping the framed Frank Miller artwork crisp and
// unobstructed with subtle Utility Ochre (#c49e38) and Stark White (#f4f6f8)
// architectural indicators.
// Edit here or with:
//   omarchy-shell lock editDesign my-darkknightnoir
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 3

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(410, Math.round(width * 0.31))

  // The Dark Knight Falls — Gotham Noir Palette
  readonly property color gothamInk: "#0c1118"
  readonly property color pureInk: "#05070a"
  readonly property color noirPanel: Qt.rgba(12 / 255, 17 / 255, 24 / 255, 0.86)
  readonly property color slateGlass: Qt.rgba(19 / 255, 26 / 255, 36 / 255, 0.90)
  readonly property color shadowInk: Qt.rgba(3 / 255, 5 / 255, 8 / 255, 0.94)
  readonly property color newsprintAsh: "#d6d8db"
  readonly property color starkWhite: "#f4f6f8"
  readonly property color utilityOchre: "#c49e38"
  readonly property color signalGold: "#e3bc4b"
  readonly property color mutedSlate: "#56606b"
  readonly property color rainSteel: "#788a99"
  readonly property color bloodCrimson: "#a83232"
  readonly property color sirenRed: "#d44848"

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = [
      "Tw Cen MT Condensed Extra Bold",
      "Franklin Gothic Demi Cond",
      "Impact",
      "Bahnschrift",
      "Adwaita Sans"
    ]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return Style.font.family
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Razor-crisp wallpaper presentation (minimal blur/dim so framed plates shine)
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.02
    dim: 0.06
    contrast: 0.02
    vignette: true
    vignetteTop: 0.10
    vignetteMiddle: 0.02
    vignetteBottom: 0.24
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Minimal Ochre & White Status Indicator
  Row {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 10
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowInk
      shadowBlur: 0.85
      shadowVerticalOffset: 2
    }

    Rectangle {
      width: 6
      height: 6
      anchors.verticalCenter: parent.verticalCenter
      color: lock.activeInput ? lock.signalGold : lock.utilityOchre
    }

    Text {
      text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
      textFormat: Text.PlainText
      color: lock.utilityOchre
      font.family: Style.font.family
      font.pixelSize: Style.font.subtitle
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: lock.fingerprintConfigured
        ? lock.fingerprintHint(lock.tr("BIOMETRIC ARMED")).toUpperCase()
        : "GOTHAM NOIR  //  LOCKED"
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.starkWhite, 0.84)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3.0
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 3. Asymmetric Bottom-Left Offset Noir Typography & Auth Block
  Rectangle {
    id: noirBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 48
    radius: 2
    color: lock.noirPanel
    border.width: 3
    border.color: lock.pureInk

    // Left vertical Utility Ochre architectural accent spine
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 5
      width: 2
      color: lock.utilityOchre
    }

    // Subtle 1px slate inner frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 5
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.utilityOchre, 0.28)
    }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 26
      anchors.rightMargin: 24
      spacing: 12

      // Eyebrow label
      Text {
        visible: !lock.hideTime
        text: "THE DARK KNIGHT FALLS"
        textFormat: Text.PlainText
        color: lock.utilityOchre
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Bold
        font.letterSpacing: 3.2
      }

      // Bold condensed Stark White time readout
      Text {
        visible: !lock.hideTime
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.starkWhite
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 7.2)
        font.weight: Font.ExtraBold
        font.letterSpacing: 4
        lineHeight: 0.92
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowInk
          shadowBlur: 0.9
          shadowVerticalOffset: 3
        }
      }

      // 1px Utility Ochre hairline rule
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 1
        color: lock.withAlpha(lock.utilityOchre, 0.78)
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.newsprintAsh
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.04)
          font.weight: Font.DemiBold
          font.letterSpacing: 2.2
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.signalGold
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.8
        }
      }

      // Inked Noir password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("Passcode")
        color: lock.slateGlass
        textColor: lock.signalGold
        mutedColor: lock.mutedSlate
        accentColor: lock.signalGold
        errorColor: lock.sirenRed
        outlineColor: lock.activeInput ? lock.signalGold : lock.utilityOchre
        outlineErrorColor: lock.bloodCrimson
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.starkWhite : lock.signalGold
      }

      // Subtle white & ochre footer status indicator
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 12
          height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.sirenRed : lock.utilityOchre
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  ENTER TO UNLOCK")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.sirenRed : lock.withAlpha(lock.starkWhite, 0.72)
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
