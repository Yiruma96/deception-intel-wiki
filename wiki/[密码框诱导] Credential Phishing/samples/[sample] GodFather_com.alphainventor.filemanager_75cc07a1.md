---
sha256: 75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d
family: "GodFather"
package: "com.alphainventor.filemanager"
app_name: "Ş‎a‎r‎k‎ı E‎v‎r‎e‎n‎i"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2024-08-26 06:59:16"
analyzed_at: 2026-12-03
---

# [样本剖析] GodFather / com.alphainventor.filemanager（`75cc07a1af57`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d/](https://bazaar.abuse.ch/sample/75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d/)
- **基础元数据**：文件名 `SarkiEvreni.mp3indir.apk` | 体积 `4,505,444` B | 标签 `apk, flxu, Godfather, keylogger, signed` | 首次捕获 `2024-08-26 06:59:16`
- **包结构与壳层特征**：应用名 `Ş‎a‎r‎k‎ı E‎v‎r‎e‎n‎i` | `minSdk=26` / `targetSdk=31` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 24 项权限）
- `android.permission.BIND_ACCESSIBILITY_SERVICE`
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.alphainventor.filemanager.Activitys.vivacissimoselftimer`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.alphainventor.filemanager.Activitys.piscifaunacytomicrosome`
- `com.alphainventor.filemanager.Activitys.Passionspurdie`
- `com.alphainventor.filemanager.intraspecificallyunanimatedness`
- `com.alphainventor.filemanager.Activitys.sunupblindedly`
- `com.alphainventor.filemanager.Activitys.nematoideanmadship`
- `com.viber.voip.MediaProjectionRequestActivity`
- `com.alphainventor.filemanager.Activitys.subentrysincipita`
- `com.alphainventor.filemanager.Activitys.Lindapannel`
- `com.alphainventor.filemanager.Activitys.trochidaydawn`

### Services（前 10 个）
- `com.alphainventor.filemanager.moplahortman`
- `com.alphainventor.filemanager.Services.nonpacifisticamuletic`
- `com.alphainventor.filemanager.Services.frugalitiespowerdriven`
- `com.viber.voip.MainService`
- `com.viber.voip.InputService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, 密码, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
