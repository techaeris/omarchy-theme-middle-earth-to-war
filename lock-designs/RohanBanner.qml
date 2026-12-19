// Middle Earth: To War! — Asymmetric Left-Aligned Hanging-Banner HUD Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored left as a dark pine-charcoal (#101410) Rohan hanging war banner HUD
// with a burnished gold border spine (#d9a441 / #f0c465), Plains Green (#5fa85a)
// accents, and Ivory Banner (#faf4e4) serif typography.
// Edit here or with:
//   omarchy-shell lock editDesign my-rohanbanner
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 8

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(486, Math.round(width * 0.35))

  // Middle Earth: To War! Palette
  readonly property color pineCharcoal: "#101410"
  readonly property color shadowValley: "#0a0d0a"
  readonly property color weatheredTimber: "#1f241c"
  readonly property color bronzeWash: "#3a331d"
  readonly property color hudPanel: Qt.rgba(16 / 255, 20 / 255, 16 / 255, 0.93)
  readonly property color innerStrip: Qt.rgba(10 / 255, 13 / 255, 10 / 255, 0.96)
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

  // 1. Crisp Middle Earth: To War! wallpaper backdrop
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.03
    dim: 0.14
    contrast: 0.04
    vignette: true
    vignetteTop: 0.18
    vignetteMiddle: 0.0
    vignetteBottom: 0.30
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Heraldic Watch Badge
  Rectangle {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    width: topBadgeRow.implicitWidth + 42
    height: 36
    radius: 6
    color: lock.hudPanel
    border.width: 1
    border.color: lock.withAlpha(lock.rohanGold, 0.72)
    clip: true

    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 6
      color: lock.rohanGold
    }

    Rectangle {
      anchors.right: parent.right
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 4
      color: lock.plainsGreen
    }

    Row {
      id: topBadgeRow
      anchors.centerIn: parent
      anchors.horizontalCenterOffset: 2
      spacing: 10

      Rectangle {
        width: 7; height: 7; radius: 3.5
        anchors.verticalCenter: parent.verticalCenter
        color: lock.plainsGreen
      }

      Text {
        text: lock.fingerprintConfigured
          ? lock.fingerprintHint(lock.tr("WARD VERIFICATION")).toUpperCase()
          : "RIDDERMARK  //  STANDARD OF THE MARK"
        textFormat: Text.PlainText
        color: lock.ivoryBanner
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Bold
        font.letterSpacing: 2.2
        anchors.verticalCenter: parent.verticalCenter
      }
    }
  }

  // 3. Asymmetric Left-Aligned Hanging-Banner HUD with Gold Border Spine
  Item {
    id: bannerBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 114

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.82
      shadowVerticalOffset: 14
    }

    // Hanging Banner Silhouette with Gilded Spear-Rod, Gold Border Spine & Pointed Base
    Canvas {
      id: bannerCanvas
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)

        var x0 = 14
        var x1 = width - 14
        var y0 = 18
        var yShoulder = height - 42
        var yTip = height - 6
        var cx = width / 2

        // Gilded horizontal hanging spear-rod across top
        var grad = ctx.createLinearGradient(0, 0, width, 0)
        grad.addColorStop(0.0, "#b38867")
        grad.addColorStop(0.25, "#f0c465")
        grad.addColorStop(0.5, "#d9a441")
        grad.addColorStop(0.75, "#f0c465")
        grad.addColorStop(1.0, "#b38867")
        ctx.fillStyle = grad
        ctx.fillRect(6, 8, width - 12, 6)

        // Spear finials
        ctx.fillStyle = "#f0c465"
        ctx.beginPath()
        ctx.moveTo(0, 11); ctx.lineTo(10, 5); ctx.lineTo(10, 17); ctx.closePath(); ctx.fill()
        ctx.beginPath()
        ctx.moveTo(width, 11); ctx.lineTo(width - 10, 5); ctx.lineTo(width - 10, 17); ctx.closePath(); ctx.fill()

        // Main dark pine-charcoal hanging banner body
        ctx.fillStyle = "rgba(16, 20, 16, 0.93)"
        ctx.beginPath()
        ctx.moveTo(x0, y0)
        ctx.lineTo(x1, y0)
        ctx.lineTo(x1, yShoulder)
        ctx.lineTo(cx, yTip)
        ctx.lineTo(x0, yShoulder)
        ctx.closePath()
        ctx.fill()

        // Outer gold border
        ctx.strokeStyle = "#d9a441"
        ctx.lineWidth = 2.0
        ctx.stroke()

        // Inner bronze hairline following banner silhouette
        ctx.strokeStyle = "rgba(179, 136, 103, 0.72)"
        ctx.lineWidth = 1.0
        ctx.beginPath()
        ctx.moveTo(x0 + 8, y0 + 8)
        ctx.lineTo(x1 - 8, y0 + 8)
        ctx.lineTo(x1 - 8, yShoulder - 4)
        ctx.lineTo(cx, yTip - 11)
        ctx.lineTo(x0 + 8, yShoulder - 4)
        ctx.closePath()
        ctx.stroke()

        // Bold Gold Border Spine along left edge with Plains Green accent bar
        ctx.fillStyle = "#d9a441"
        ctx.fillRect(x0 + 14, y0 + 18, 6, yShoulder - y0 - 32)
        ctx.fillStyle = "#5fa85a"
        ctx.fillRect(x0 + 23, y0 + 18, 3, yShoulder - y0 - 32)

        // Bottom tip emerald-gold diamond
        ctx.fillStyle = "#f0c465"
        ctx.beginPath()
        ctx.moveTo(cx, yTip - 26)
        ctx.lineTo(cx + 6, yTip - 20)
        ctx.lineTo(cx, yTip - 14)
        ctx.lineTo(cx - 6, yTip - 20)
        ctx.closePath()
        ctx.fill()
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.top: parent.top
      anchors.leftMargin: 56
      anchors.rightMargin: 32
      anchors.topMargin: 44
      spacing: 11

      // Eyebrow row
      Row {
        visible: !lock.hideTime
        width: parent.width
        spacing: 8

        Rectangle {
          width: 16; height: 4; radius: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.rohanGold
        }

        Text {
          text: "SECOND AGE"
          textFormat: Text.PlainText
          color: lock.rohanGold
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.78)
          font.weight: Font.Bold
          font.letterSpacing: 2.2
        }

        Text {
          text: "//  TO WAR!"
          textFormat: Text.PlainText
          color: lock.plainsGreen
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.78)
          font.weight: Font.Bold
          font.letterSpacing: 1.8
        }
      }

      // Bold Ivory Banner Clock
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.ivoryBanner
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.8)
        font.weight: Font.Bold
        font.letterSpacing: 4
        minimumPixelSize: 30
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.92
      }

      // Heraldic Status Strip
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 28
        radius: 5
        color: lock.innerStrip
        border.width: 1
        border.color: lock.weatheredTimber

        Row {
          anchors.left: parent.left
          anchors.leftMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 6

          Rectangle { width: 10; height: 5; radius: 2; anchors.verticalCenter: parent.verticalCenter; color: lock.rohanGold }
          Rectangle { width: 10; height: 5; radius: 2; anchors.verticalCenter: parent.verticalCenter; color: lock.brightGold }
          Rectangle { width: 10; height: 5; radius: 2; anchors.verticalCenter: parent.verticalCenter; color: lock.plainsGreen }

          Text {
            text: "ROHAN // #101410"
            textFormat: Text.PlainText
            color: lock.warmCream
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.70)
            font.weight: Font.Medium
            font.letterSpacing: 1.5
            anchors.verticalCenter: parent.verticalCenter
          }
        }

        Row {
          anchors.right: parent.right
          anchors.rightMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 6

          Text {
            text: "BEACONS LIT"
            textFormat: Text.PlainText
            color: lock.brightGold
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.68)
            font.weight: Font.Bold
            anchors.verticalCenter: parent.verticalCenter
          }

          Rectangle { width: 6; height: 6; radius: 3; anchors.verticalCenter: parent.verticalCenter; color: lock.plainsGreen }
        }
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.warmCream
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.88)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.mistySage
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.Medium
          font.letterSpacing: 1.6
        }
      }

      // Passcode Field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 6
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("ENTER WATCHWORD")
        color: lock.innerStrip
        textColor: lock.ivoryBanner
        mutedColor: lock.agedStone
        accentColor: lock.rohanGold
        errorColor: lock.brightEmber
        outlineColor: lock.activeInput ? lock.brightGold : lock.withAlpha(lock.rohanGold, 0.65)
        outlineErrorColor: lock.forgeEmber
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.ivoryBanner : lock.warmCream
      }

      // Footer status row
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 14; height: 4; radius: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.forgeEmber : lock.plainsGreen
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 GATE WARD TRIGGERED" : "%1 GATE WARDS TRIGGERED").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  KEEP SEALED")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.brightEmber : lock.warmCream
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.Medium
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
