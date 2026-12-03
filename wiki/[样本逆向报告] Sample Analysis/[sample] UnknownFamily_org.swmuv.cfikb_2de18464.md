---
sha256: 2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406
family: "UnknownFamily"
package: "org.swmuv.cfikb"
app_name: "Avianca"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-11-25 02:39:26"
analyzed_at: 2026-12-03
---

# [样本剖析] UnknownFamily / org.swmuv.cfikb（`2de18464e34b`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406/](https://bazaar.abuse.ch/sample/2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406/)
- **基础元数据**：文件名 `al-avianca.apk` | 体积 `26,156,068` B | 标签 `Android, apk, banking, golddigger` | 首次捕获 `2025-11-25 02:39:26`
- **包结构与壳层特征**：应用名 `Avianca` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 44 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.tgyhy.mediacodec.connect.ui.MediaCodecVideoConnectActivity`
- `com.tgyhy.mediacodec.compose.ui.MediaCodecAudioComposeActivity`
- `asd.fgh.thaw.TA`
- `app.ijygr.edfwx.ui.SettingSafePwdActivity`
- `asd.fgh.thaw.BA`
- `io.wakob.olyha.AliasActivity`
- `io.wakob.olyha.GoogleActivity`
- `fdaffmfdaf.dfdafafdf.gfgfgfg.LoginActivity`
- `com.bw.netmonitor.NetReportActivity`
- `fdaffmfdaf.dfdafafdf.gfgfgfg.AirLinesRegisterFirstActivity`
- `io.vovdo.tgfai.util.UtilsTransActivity4MainProcess`
- `fdaffmfdaf.dfdafafdf.gfgfgfg.AirLinesRegisterSecondActivity`

### Services（前 10 个）
- `net.bvupi.bpmrf.TempForegroundService`
- `app.ijygr.edfwx.service.FocusService`
- `app.ijygr.edfwx.record.DisplayService`
- `app.ijygr.edfwx.record.CameraService`
- `app.ijygr.edfwx.record.AudioService`
- `app.ijygr.edfwx.service.RemoteService`
- `app.ijygr.edfwx.record.LiveKitService`
- `app.ijygr.edfwx.record.ScreenRecordService`
- `com.fg.test.B`
- `com.tgyhy.mediacodec.wrpper.server.CameraService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 无障碍, 辅助功能, 服务, update, 更新, password, 密码, pin, cvv, otp, 验证码, install, overlay, chrome, security, verify, bank, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2de18464e34be5254a6f298e7968d9a867854321750d5e8ab2543865c2082406.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
