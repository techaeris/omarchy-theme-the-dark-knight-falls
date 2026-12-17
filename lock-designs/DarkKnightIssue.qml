// The Dark Knight Falls — Centered Prestige-Comic Masthead Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a heavy black ink (#05070a) prestige issue masthead card with crisp
// 1px Utility Ochre (#c49e38) inner hairline rule, bold condensed clock, date,
// and live weather readout over framed Gotham Noir plates.
// Edit here or with:
//   omarchy-shell lock editDesign my-darkknightissue
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 4

  // The Dark Knight Falls — Gotham Noir Palette
  readonly property color gothamInk: "#0c1118"
  readonly property color pureInk: "#05070a"
  readonly property color wetSlate: Qt.rgba(19 / 255, 26 / 255, 36 / 255, 0.88)
  readonly property color cardScrim: Qt.rgba(12 / 255, 17 / 255, 24 / 255, 0.88)
  readonly property color inputFill: Qt.rgba(12 / 255, 17 / 255, 24 / 255, 0.92)
  readonly property color shadowInk: Qt.rgba(3 / 255, 5 / 255, 8 / 255, 0.94)
  readonly property color cowlShadow: "#243447"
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
    ? (weather.condition.length > 0 ? weatherTemp + "  //  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Gotham Noir wallpaper with restrained atmospheric vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.12
    dim: 0.22
    contrast: 0.04
    vignette: true
    vignetteTop: 0.22
    vignetteMiddle: 0.04
    vignetteBottom: 0.28
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Prestige-Comic Issue Masthead Clock Card
  Rectangle {
    id: mastheadCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(mastheadCol.implicitWidth + 116, 490)
    height: mastheadCol.implicitHeight + 64
    radius: 2
    color: lock.cardScrim
    border.width: 4
    border.color: lock.pureInk
    clip: true

    // Crisp 1px Utility Ochre inner comic-plate hairline rule
    Rectangle {
      anchors.fill: parent
      anchors.margins: 8
      radius: 1
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.utilityOchre, 0.85)
    }

    // Top prestige issue masthead accent bar
    Rectangle {
      anchors.top: parent.top
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.topMargin: 8
      anchors.leftMargin: 8
      anchors.rightMargin: 8
      height: 3
      color: lock.utilityOchre
    }

    // Corner comic registration ticks
    Rectangle { x: 16; y: 18; width: 14; height: 1; color: lock.withAlpha(lock.signalGold, 0.7) }
    Rectangle { x: 16; y: 18; width: 1; height: 14; color: lock.withAlpha(lock.signalGold, 0.7) }
    Rectangle { x: parent.width - 30; y: 18; width: 14; height: 1; color: lock.withAlpha(lock.signalGold, 0.7) }
    Rectangle { x: parent.width - 17; y: 18; width: 1; height: 14; color: lock.withAlpha(lock.signalGold, 0.7) }

    Column {
      id: mastheadCol
      anchors.centerIn: parent
      spacing: 8

      // Issue header strip
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 12

        Rectangle {
          width: 24; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.utilityOchre
        }

        Text {
          text: "THE DARK KNIGHT FALLS  //  GOTHAM NOIR"
          textFormat: Text.PlainText
          color: lock.utilityOchre
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.86)
          font.weight: Font.Bold
          font.letterSpacing: 3.4
        }

        Rectangle {
          width: 24; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.utilityOchre
        }
      }

      // Bold condensed graphic-novel masthead clock
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.starkWhite
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 8.4)
        font.weight: Font.ExtraBold
        font.letterSpacing: 6
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowInk
          shadowBlur: 0.9
          shadowScale: 1.02
          shadowVerticalOffset: 3
        }
      }

      // 1px Utility Ochre rule dividing clock from date/weather
      Rectangle {
        anchors.horizontalCenter: parent.horizontalCenter
        width: Math.min(mastheadCard.width - 96, 360)
        height: 1
        color: lock.utilityOchre
      }

      // Prestige date line
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 4
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.newsprintAsh
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.18)
        font.weight: Font.DemiBold
        font.letterSpacing: 3.2
      }

      // Live Gotham weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.signalGold
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.02)
        font.letterSpacing: 2.0
      }
    }
  }

  // 3. Centered Inked Password Field & Prestige Footer
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.16)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 356
      height: 50
      radius: 3
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER PASSCODE")
      color: lock.inputFill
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

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  A TRIBUTE TO FRANK MILLER")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.sirenRed : lock.withAlpha(lock.rainSteel, 0.90)
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.96)
      font.weight: Font.DemiBold
      font.letterSpacing: 3.0
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowInk
        shadowBlur: 0.9
        shadowVerticalOffset: 2
      }
    }
  }
}
