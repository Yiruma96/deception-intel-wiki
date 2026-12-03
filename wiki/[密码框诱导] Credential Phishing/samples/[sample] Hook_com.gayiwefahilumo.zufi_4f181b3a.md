---
sha256: 4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57
family: "Hook"
package: "com.gayiwefahilumo.zufi"
app_name: "GoogleChrome"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-02-08 02:08:22"
analyzed_at: 2026-12-03
---

# [样本剖析] Hook / com.gayiwefahilumo.zufi（`4f181b3a4265`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57/](https://bazaar.abuse.ch/sample/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57/)
- **基础元数据**：文件名 `4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk` | 体积 `2,284,454` B | 标签 `apk, Ermac, Hook` | 首次捕获 `2025-02-08 02:08:22`
- **包结构与壳层特征**：应用名 `GoogleChrome` | `minSdk=27` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.guguyitojotupe.rocijome.zodigo`
- `com.guguyitojotupe.rocijome.fubonabakewe.zaxoyafimo`
- `com.guguyitojotupe.rocijome.segocapivevoxo`
- `com.guguyitojotupe.rocijome.mibupucepajise.pinahi`
- `com.gayiwefahilumo.zufi.wamubofipoda`
- `com.guguyitojotupe.rocijome.wanezahapano.bore`
- `com.guguyitojotupe.rocijome.ratasereca`
- `com.guguyitojotupe.rocijome.sarorenuhewebo.kihapecawala.mobazijediru`
- `com.guguyitojotupe.rocijome.fubonabakewe.heha`
- `com.guguyitojotupe.rocijome.jamujosemege`
- `com.guguyitojotupe.rocijome.guku.himoneci`

### Services（前 10 个）
- `com.guguyitojotupe.rocijome.reki.zegufeyomuku`
- `androidx.room.MultiInstanceInvalidationService`
- `com.guguyitojotupe.rocijome.guku.xadohemohaxidevu`
- `com.guguyitojotupe.rocijome.guku.paje`
- `com.guguyitojotupe.rocijome.yicecavufanudaca.rexelexadu`
- `com.guguyitojotupe.rocijome.fihisejozudoka.xeyuyiyi`
- `androidx.work.impl.background.systemjob.SystemJobService`
- `com.guguyitojotupe.rocijome.fubonabakewe.ficitu`
- `androidx.work.impl.foreground.SystemForegroundService`
- `androidx.work.impl.background.systemalarm.SystemAlarmService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://176.65.134.52:3434`
- `https://accounts.google.com/_/lookup/accountlookup`
- `https://accounts.google.com/_/signin/challenge`
- `https://accounts.google.com/signin/v2/identifier`
- `https://ads.google.com`
- `https://api.whatsapp.com/send?phone=`
- `https://mail.google.com`
- `https://myaccount.google.com`
- `https://passwords.google.com`
- `https://pay.google.com`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, cvv, otp, wallet, seed, mnemonic, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
