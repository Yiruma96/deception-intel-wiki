---
sha256: bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa
family: "GoldDigger"
package: "com.aa.bb"
app_name: "PLN Mobile"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-06-30 15:25:27"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bba9bc21a322ea0e\\bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\GoldDigger__bba9bc21a3"
sample_on_disk: true
---

# [样本剖析] GoldDigger / com.aa.bb（`bba9bc21a322`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bba9bc21a322ea0e/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bba9bc21a322ea0e\bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk`)
> - 加密归档包：[bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GoldDigger__bba9bc21a3](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/GoldDigger__bba9bc21a3) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\GoldDigger__bba9bc21a3`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa/](https://bazaar.abuse.ch/sample/bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa/)
- **基础元数据**：文件名 `pln_mobile.apk` | 体积 `13,750,997` B | 标签 `apk, Golddigger, signed` | 首次捕获 `2026-06-30 15:25:27`
- **包结构与壳层特征**：应用名 `PLN Mobile` | `minSdk=26` / `targetSdk=32` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 49 项权限）
- `android.permission.BIND_ACCESSIBILITY_SERVICE`
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`res/xml/touch_accessibility_service_config.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.SettingInquirePwdActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.WaitCheckActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.SettingSafePwdActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.ActivationActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.CheckPermissionActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.TransplentPermissionActivity`
- `hvghfdur.hfbuhgpg.ubjmglfd.ui.UploadIDPhotosActivity`
- `asd.fgh.thaw.TA`
- `asd.fgh.thaw.BA`
- `asd.fgh.component.AliasActivity`
- `asd.fgh.component.GoogleActivity`
- `asd.kkalive.com.daemon.activity.StrategyIDSAAAActivity`

### Services（前 10 个）
- `androidx.work.impl.background.systemjob.SystemJobService`
- `androidx.room.MultiInstanceInvalidationService`
- `asd.kkdaemon.core.SupportWorkerService`
- `com.tencent.matrix.backtrace.WarmUpService`
- `com.blankj.utilcode.util.MessengerUtils$ServerService`
- `asd.fgh.provider.NewProcessService`
- `hvghfdur.hfbuhgpg.ubjmglfd.service.FocusService`
- `hvghfdur.hfbuhgpg.ubjmglfd.record.DisplayService`
- `hvghfdur.hfbuhgpg.ubjmglfd.record.CameraService`
- `hvghfdur.hfbuhgpg.ubjmglfd.record.AudioService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://xxxxxx`
- `https://issuetracker.google.com/issues/new?component=413107&template=1096568`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 无障碍, 辅助功能, 服务, update, 更新, password, 密码, pin, cvv, otp, 验证码, seed, install, overlay, chrome, security, verify, bank, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `bba9bc21a322ea0e1737c5fa64057d12f133a3ebed6007ffed979b3d6099f6aa.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
