// Middle Earth: To War! — Centered Gilded Rohan Plaque Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered gilded pine-charcoal plaque (#101410), Ivory Banner
// (#faf4e4) clock, and Rohan Gold (#d9a441) / Bright Gold (#f0c465) / Plains
// Green (#5fa85a) segmented heraldic framing.
// Edit here or with:
//   omarchy-shell lock editDesign my-rohancenter
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 8

  // Middle Earth: To War! Palette
  readonly property color pineCharcoal: "#101410"
  readonly property color shadowValley: "#0a0d0a"
  readonly property color weatheredTimber: "#1f241c"
  readonly property color bronzeWash: "#3a331d"
  readonly property color cardSurface: Qt.rgba(16 / 255, 20 / 255, 16 / 255, 0.92)
  readonly property color inputFill: Qt.rgba(10 / 255, 13 / 255, 10 / 255, 0.96)
  readonly property color softShadow: Qt.rgba(4 / 255, 7 / 255, 4 / 255, 0.84)
  readonly property color warmCream: "#e8dec6"
  readonly property color ivoryBanner: "#faf4e4"
  readonly property color agedStone: "#8e8a78"
  readonly property color rohanGold: "#d9a441"
  readonly property color brightGold: "#f0c465"
  readonly property color plainsGreen: "#5fa85a"
  readonly property color brightGreen: "#7ecc76"
  readonly property color forgeEmber: "#c95b3c"
  readonly property color brightEmber: "#e67855"
  readonly property color horseBronze: "#b38867"
  readonly property color mistySage: "#75b8a8"

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Garamond", "Georgia", "Noto Serif", "Liberation Serif", "DejaVu Serif"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "serif"
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Liberation Mono", "DejaVu Sans Mono"]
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

  // 1. Active Middle Earth: To War! wallpaper with forest-charcoal vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.04
    dim: 0.22
    contrast: 0.04
    vignette: true
    vignetteTop: 0.30
    vignetteMiddle: 0.08
    vignetteBottom: 0.38
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Gilded Rohan Plaque
  Rectangle {
    id: centerPlaque
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(clockCol.implicitWidth + 204, 660)
    height: clockCol.implicitHeight + 118
    radius: 8
    color: lock.cardSurface
    border.width: 2
    border.color: lock.rohanGold
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.86
      shadowVerticalOffset: 14
    }

    // Ornate Gold & Emerald Segmented Plaque Framing + Sunburst Halo
    Canvas {
      id: rohanPlaqueFrame
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)
        var cx = width / 2
        var cy = height / 2

        // Subtle Rohan sun-wheel concentric rings behind clock
        ctx.save()
        ctx.strokeStyle = "rgba(217,164,65,0.14)"
        ctx.lineWidth = 1.4
        ctx.beginPath()
        ctx.arc(cx, cy, Math.min(width, height) * 0.44, 0, Math.PI * 2)
        ctx.stroke()

        ctx.strokeStyle = "rgba(95,168,90,0.16)"
        ctx.setLineDash([6, 8])
        ctx.beginPath()
        ctx.arc(cx, cy, Math.min(width, height) * 0.36, 0, Math.PI * 2)
        ctx.stroke()
        ctx.setLineDash([])
        ctx.restore()

        // Inner bronze hairline frame
        ctx.strokeStyle = "rgba(179,136,103,0.72)"
        ctx.lineWidth = 1.1
        ctx.strokeRect(10, 10, width - 20, height - 20)

        // Gold/Emerald segmented top & bottom heraldic rails
        var pad = 18
        var barH = 5
        ctx.fillStyle = "#d9a441"
        ctx.fillRect(pad, pad, 132, barH)
        ctx.fillStyle = "#5fa85a"
        ctx.fillRect(pad + 140, pad, 56, barH)
        ctx.fillStyle = "#5fa85a"
        ctx.fillRect(width - pad - 196, pad, 56, barH)
        ctx.fillStyle = "#d9a441"
        ctx.fillRect(width - pad - 132, pad, 132, barH)

        var by = height - pad - barH
        ctx.fillStyle = "#5fa85a"
        ctx.fillRect(pad, by, 132, barH)
        ctx.fillStyle = "#f0c465"
        ctx.fillRect(pad + 140, by, 56, barH)
        ctx.fillStyle = "#f0c465"
        ctx.fillRect(width - pad - 196, by, 56, barH)
        ctx.fillStyle = "#5fa85a"
        ctx.fillRect(width - pad - 132, by, 132, barH)

        // Sculpted gilded corner diamond pins
        function drawDiamond(x, y, r, fillCol) {
          ctx.fillStyle = fillCol
          ctx.beginPath()
          ctx.moveTo(x, y - r)
          ctx.lineTo(x + r, y)
          ctx.lineTo(x, y + r)
          ctx.lineTo(x - r, y)
          ctx.closePath()
          ctx.fill()
        }
        drawDiamond(18, 18, 5, "#f0c465")
        drawDiamond(width - 18, 18, 5, "#f0c465")
        drawDiamond(18, height - 18, 5, "#f0c465")
        drawDiamond(width - 18, height - 18, 5, "#f0c465")
        drawDiamond(cx, 18, 4.5, "#5fa85a")
        drawDiamond(cx, height - 18, 4.5, "#5fa85a")
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Heraldic Eyebrow
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 12

        Rectangle {
          width: 30; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.rohanGold
        }

        Text {
          text: "MIDDLE EARTH  •  TO WAR!"
          textFormat: Text.PlainText
          color: lock.rohanGold
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.80)
          font.weight: Font.Bold
          font.letterSpacing: 3.2
        }

        Rectangle {
          width: 30; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.plainsGreen
        }
      }

      // Centered Ivory Banner (#faf4e4) Clock with subtle warm gold/emerald depth
      Item {
        anchors.horizontalCenter: parent.horizontalCenter
        width: mainClockRow.implicitWidth + 12
        height: mainClockRow.implicitHeight

        Row {
          anchors.centerIn: parent
          anchors.horizontalCenterOffset: -2.0
          spacing: 8
          opacity: 0.22

          Text {
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.rohanGold
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 8.2)
            font.weight: Font.Bold
            font.letterSpacing: 6
          }
          Text {
            text: ":"
            textFormat: Text.PlainText
            color: lock.rohanGold
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.0)
            font.weight: Font.Bold
            anchors.verticalCenter: parent.verticalCenter
            anchors.verticalCenterOffset: -6
          }
          Text {
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.rohanGold
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 8.2)
            font.weight: Font.Bold
            font.letterSpacing: 6
          }
        }

        Row {
          id: mainClockRow
          anchors.centerIn: parent
          spacing: 8

          Text {
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.ivoryBanner
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 8.2)
            font.weight: Font.Bold
            font.letterSpacing: 6
          }

          Text {
            text: ":"
            textFormat: Text.PlainText
            color: lock.rohanGold
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.0)
            font.weight: Font.Bold
            anchors.verticalCenter: parent.verticalCenter
            anchors.verticalCenterOffset: -6
          }

          Text {
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.ivoryBanner
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 8.2)
            font.weight: Font.Bold
            font.letterSpacing: 6
          }
        }
      }

      // Gold & Emerald Segmented Divider
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Rectangle { width: 82; height: 4; radius: 2; color: lock.rohanGold }
        Rectangle { width: 42; height: 4; radius: 2; color: lock.plainsGreen }
        Rectangle { width: 16; height: 4; radius: 2; color: lock.brightGold }
        Rectangle { width: 42; height: 4; radius: 2; color: lock.plainsGreen }
        Rectangle { width: 82; height: 4; radius: 2; color: lock.rohanGold }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 4
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.warmCream
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.92)
        font.weight: Font.Medium
        font.letterSpacing: 2.6
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.mistySage
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Medium
        font.letterSpacing: 2.2
      }
    }
  }

  // 3. Centered Passcode Input & Banner Status Pill
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.17)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 392
      height: 50
      radius: 8
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("SPEAK FRIEND AND ENTER")
      color: lock.inputFill
      textColor: lock.ivoryBanner
      mutedColor: lock.agedStone
      accentColor: lock.rohanGold
      errorColor: lock.brightEmber
      outlineColor: lock.activeInput ? lock.brightGold : lock.withAlpha(lock.rohanGold, 0.72)
      outlineErrorColor: lock.forgeEmber
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.ivoryBanner : lock.warmCream
    }

    Rectangle {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      width: statusText.implicitWidth + 40
      height: 30
      radius: 6
      color: lock.cardSurface
      border.width: 1
      border.color: lock.failedAttempts > 0 ? lock.forgeEmber : lock.withAlpha(lock.rohanGold, 0.65)

      Text {
        id: statusText
        anchors.centerIn: parent
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "1 GATE WARD TRIGGERED" : "%1 GATE WARDS TRIGGERED").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  //  RIDDERMARK WATCH  •  PRESS ENTER")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.brightEmber : lock.warmCream
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Medium
        font.letterSpacing: 2.0
      }
    }
  }
}
