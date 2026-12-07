---
sha256: b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99
family: "UnknownFamily"
package: "com.r9nkvx.qw2mpl"
app_name: "NKV Verify"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-10-19 23:39:40"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\b2270c29b3d0a49a\\\\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["on_device_ocr", "mqtt_webrtc_remote_channel"]
coercion_mechanisms: ["app_verification_lure"]
evasion_techniques: ["encrypted_manifest_anti_analysis", "randomized_package_name"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — AndroidManifest.xml 加密、无 UI 文案可提取，SG 的页面文本判定不可达。
- **落盘二进制精确校验**：`SHA-256 = b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//b2270c29b3d0a49a//b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.apk)

**实证复核摘要**：MD 记录名为 NKV Verify 的 48MB 未知家族 APK，静态仅见 4 dex 与端侧 OCR、MQTT、WebRTC 原生库组合；AndroidManifest.xml 加密属反分析特征，权限、a11y 与 UI 均不可静态核验，恶意子类判定受静态边界严格限制。

**本地磁盘实测证据锚点**：
- APK 共 772 条目、4 个 dex（classes.dex 至 classes4.dex），含 libmlkit_google_ocr_pipeline.so、libmqttx.so、libjingle_peerconnection_so.so 及 crashlytics 系列库
- 解析报错为 AndroidManifest.xml is encrypted, password required for extraction，cert_files 为空、权限与签名均未能核验

**自查纠偏记录（较旧版报告修正项）**：
- apk_parse_error：AndroidManifest.xml 加密需口令，manifest_permissions 与 a11y_and_perm_hits 缺失，批次 PERM_NO_A11Y 等权限类结论无法实测确认
- packer_hits 未采集且 manifest 加密，静态无法排除加壳或保护壳，任何具体权限/行为断言均属越界
<!-- CLAUDE_AUDIT_END -->
