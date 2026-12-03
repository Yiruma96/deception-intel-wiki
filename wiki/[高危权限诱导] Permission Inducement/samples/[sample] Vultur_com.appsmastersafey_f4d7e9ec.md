---
sha256: f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2
family: "Vultur"
package: "com.appsmastersafey"
app_name: "Protection Guard"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-04-22 09:59:02"
analyzed_at: 2026-12-03
---

# [样本剖析] Vultur / com.appsmastersafey（`f4d7e9ec4eda`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2/](https://bazaar.abuse.ch/sample/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2/)
- **基础元数据**：文件名 `8e83d178c1a3b9da0c71c613e2c77647.apk` | 体积 `2,191,141` B | 标签 `Android, Apk, Trojan, Vultur` | 首次捕获 `2025-04-22 09:59:02`
- **包结构与壳层特征**：应用名 `Protection Guard` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 18 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.RECORD_AUDIO`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.appsmastersafey.lib.ScpActivity`
- `com.appsmastersafey.dpm.SetupProfileActivity`
- `com.appsmastersafey.bot.CloseAppDialogActivity`
- `com.appsmastersafey.dpm.ProvisioningSuccessActivity`
- `com.appsmastersafey.bot.WebViewActivity`
- `com.appsmastersafey.dpm.EnableProfileActivity`
- `com.appsmastersafey.bot.AwesomeDialogActivity`
- `com.appsmastersafey.usc.UnlockScreenCaptureActivity`
- `com.appsmastersafey.bot.RequestAudioPermissionsActivity`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.appsmastersafey.bot.RequestStorageAccessActivity`
- `com.appsmastersafey.bot.AccessibilityRequestActivity`

### Services（前 10 个）
- `com.google.android.datatransport.runtime.backends.TransportBackendDiscovery`
- `com.google.firebase.components.ComponentDiscoveryService`
- `com.google.android.datatransport.runtime.scheduling.jobscheduling.JobInfoSchedulerService`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `com.appsmastersafey.bot.WebViewService`
- `com.appsmastersafey.bot.AccessibilityRequestService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`
- `com.appsmastersafey.lib.VncService`
- `com.appsmastersafey.lib.AcService`
- `com.appsmastersafey.usc.services.ScreenRecordService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://%s/%s/%s`
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, install, overlay, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
