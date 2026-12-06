---
sha256: b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99
family: "UnknownFamily"
package: "com.r9nkvx.qw2mpl"
app_name: "NKV Verify"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-10-19 23:39:40"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b2270c29b3d0a49a\\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip"
sample_on_disk: true
---

# [样本剖析] UnknownFamily / com.r9nkvx.qw2mpl（`b2270c29b3d0`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b2270c29b3d0a49a/b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b2270c29b3d0a49a\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk`)
> - 加密归档包：[b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99/](https://bazaar.abuse.ch/sample/b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99/)
- **基础元数据**：文件名 `b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk` | 体积 `48,170,999` B | 标签 `` | 首次捕获 `2026-10-19 23:39:40`
- **包结构与壳层特征**：应用名 `NKV Verify` | `minSdk=21` / `targetSdk=36` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 61 项权限）
- `android.permission.BIND_ACCESSIBILITY_SERVICE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`res/layout/activity_fake_accessibility.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.nirenr.talkman.Activity.FirstActivity`
- `com.blankj.utilcode.util.UtilsTransActivity4MainProcess`
- `com.nirenr.talkman.Activity.ShoporaPinActivity`
- `com.nirenr.talkman.Activity.TestUpdateDialog`
- `com.blankj.utilcode.util.UtilsTransActivity`
- `com.nirenr.talkman.permissionflow.PermissionFlowProxyActivity`
- `com.nirenr.talkman.Activity.GuideActivity`
- `com.nirenr.talkman.Activity.RequestScreenActivity`
- `com.nirenr.talkman.Activity.WakeScreenActivity`
- `com.nirenr.talkman.Activity.MsgHubActivity`
- `com.nirenr.talkman.Activity.NotificationEntryActivity`
- `com.google.android.gms.common.api.GoogleApiActivity`

### Services（前 10 个）
- `com.nirenr.talkman.keepalive.KeepDeskJobService`
- `com.nirenr.talkman.anchor.AnchorControlService`
- `com.nirenr.talkman.a11y.keepalive.A11yScreenOffSilentAudioService`
- `com.nirenr.talkman.keepalive.account.KeepLinkSyncService`
- `com.nirenr.talkman.transport.ipc.TransportBridgeService`
- `com.nirenr.talkman.Serivce.SimpleScreenShareService`
- `androidx.work.multiprocess.RemoteWorkManagerService`
- `androidx.work.impl.background.gcm.WorkManagerGcmService`
- `com.nirenr.talkman.notification.NotifyCoreService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`无`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
