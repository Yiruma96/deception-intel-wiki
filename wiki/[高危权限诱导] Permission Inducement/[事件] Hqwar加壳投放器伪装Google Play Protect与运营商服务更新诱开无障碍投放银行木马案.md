---
title: "[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
tags: ["高危权限诱导", "无障碍服务", "Hqwar", "强加壳投放器", "Google Play Protect伪装", "服务更新伪装", "空白描述", "在野样本"]
family: "Hqwar"
platform: "Android"
---

# [事件] Hqwar 加壳投放器伪装 Google Play Protect 与运营商服务更新诱开无障碍投放银行木马案

## 1. 事件与威胁概要
Hqwar 是面向全球及土耳其/欧洲金融目标的多态 Android 银行木马加壳投放器家族（Zimperium z9 等机构持续追踪），核心特征是将全部业务类、无障碍服务实现、引导 UI 弹窗与跳转逻辑整体加密封装于高熵非标准载荷文件（如 `unknown/include/monthly.b32`、`unknown/templates/main.tpl`）中，明文 `classes.dex` 仅保留数十个混淆脱壳桩类。外层 Manifest 则冒用 `Google Play Service` / `Google Play Protect` 或土耳其语 `Servis Güncellemesi`（服务更新）身份诱导开启全局无障碍与悬浮窗权限。

## 2. 典型诱导机制与检测要点
1. **静态高熵隐藏 vs. Manifest 强身份伪装错配**：尽管主 DEX 静态检索不到 `ACTION_ACCESSIBILITY_SETTINGS` 与弹窗文案，但其 Manifest 中声明的无障碍服务 `android:label` 冒用系统安全组件（如 `Google Play Protect`）、`android:description` 完全留空、`settingsActivity` 残留无关模板值 `com.example.root.myapplication.MainActivity`，且包含大量 `android:label=""` 配空白 PNG 图标、`excludeFromRecents=true` 的隐藏 Activity。
2. **真机动态 UTG 证实拒权降级与多权限串联**：在真机测试中，部分变体（如 `579fe1f6a9`）在用户拒绝无障碍“完全控制设备”警告后，会在 2 秒内迅速切换拉起电池优化白名单系统弹窗（`Let app always run in background?`），尝试保活等待下一轮诱导。

## 3. 公开参考来源
- Zimperium Labs: *How Zimperium's z9 Detected Unknown Mobile Malware Overlooked by the AV Industry* (`hxxps://blog[.]zimperium[.]com/how-zimperiums-z9-detected-unknown-mobile-malware-overlooked-by-the-av-industry/`)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Tordow_TripleIdCloudDEX_c86f3ea9|[sample] Android_Tordow_TripleIdCloudDEX_c86f3ea9（Tordow云端DEX加载器：Android Security Update三套割裂身份+占位符description+冷启动秒藏图标）]]（`sha256:c86f3ea9002c` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Wotby_TeleepochODMSettings_fe1e6cff|[sample] Android_Wotby_TeleepochODMSettings_fe1e6cff（Wotby供应链/ODM签名加壳样本：深圳Teleepoch证书签发com.android.settings+78权限+BaseDexClassLoader）]]（`sha256:fe1e6cff49e2` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Pipe_SystemSettingsAOSPKey_11879714|[sample] Android_Pipe_SystemSettingsAOSPKey_11879714（Pipe系统级插件加载器：冒用com.android.settings与android.uid.system+AOSP测试密钥云端加载二阶段DEX）]]（`sha256:11879714f901` · 本地APK与审计目录已落盘）
- [Hqwar (`com.fqaqkdwn.uhkshvhv` / `7c2edd82`) — 高熵密文monthly.b32冒充Google Play Protect诱开无障碍实测逆向](samples/[sample]%20Hqwar_com.fqaqkdwn.uhkshvhv_7c2edd82.md)
- [Hqwar (`com.xhqlob.doscby` / `579fe1f6`) — 土耳其语服务更新加密投放器拒权转索电池白名单实测逆向](samples/[sample]%20Hqwar_com.xhqlob.doscby_579fe1f6.md)
- [[[sample] Hqwar_FakeAndroidSupport_d20e9a10]] — 真机 UTG 实测 Hqwar 样本，桌面与无障碍同名伪装土耳其语 `Servis Güncellemesi`（系统服务更新）且省略描述，将真实反射引导代码隐藏于仿冒官方支持库的 `android.support` 命名空间，叠加短信拦截、悬浮窗与用量统计权限。
- [[[sample] Hqwar_PayLifeBlankActivities_89f6e2ec]] — 真机 UTG 实测 Hqwar 投放器，冒充欧洲支付安全品牌 `PayLife Kartensicherheit`，Manifest 声明零描述的 `PayLife` 无障碍服务与十余个空标签 `excludeFromRecents/singleTask` 隐蔽跳板 Activity，真实实现类由启动时字节数组解密反射装载。
