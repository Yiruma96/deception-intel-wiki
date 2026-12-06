---
sha256: f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2
family: "Vultur"
package: "com.appsmastersafey"
app_name: "Protection Guard"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-04-22 09:59:02"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f4d7e9ec4eda034c\\f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\Vultur__f4d7e9ec4e"
sample_on_disk: true
---

# [样本剖析] Vultur / com.appsmastersafey（`f4d7e9ec4eda`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f4d7e9ec4eda034c/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f4d7e9ec4eda034c\f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.apk`)
> - 加密归档包：[f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Vultur__f4d7e9ec4e](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/Vultur__f4d7e9ec4e) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Vultur__f4d7e9ec4e`)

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
