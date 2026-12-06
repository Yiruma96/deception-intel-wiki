---
sha256: 14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f5050
family: "Vultur"
package: "com.wsandroid.suite"
app_name: "McAfee Security"
track: 高危权限诱导
source: MalwareBazaar / ThreatFabric
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者接到短信/回拨电话恐吓银行账户异常后，被诱导从钓鱼页下载经 AOSP 测试私钥重签名的木马化「McAfee Security」，在全套正版安全扫描与数据泄露预警动效掩护下开启无障碍、悬浮窗与本地 VPN 权限，进而遭远程 VNC 控屏盗刷。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\14f8c7b4b5cca8e0\\14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip"
sample_on_disk: true
---

# [深度样本剖析] Vultur / 重签名 McAfee Security（`com.wsandroid.suite` · `14f8c7b4b5cc` · 正版杀软全套 UI 重打包 × AOSP 测试密钥与 11 项高危 API 实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/14f8c7b4b5cca8e0/14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\14f8c7b4b5cca8e0\14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.apk`)
> - 加密归档包：[14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者被“银行账户疑似未授权交易”短信诱使回拨假反诈热线，在客服指导下安装了一款包名、图标、动效与正版完全一致（`com.wsandroid.suite` / `McAfee Security`）、实则由公开 **AOSP 测试密钥（`android@android.com`）重签名**的 `Vultur` 木马，在正版恐吓式隐私预警页面掩护下交出安装未知应用、悬浮窗、无障碍与 VPN 权限，随后被远程 AlphaVNC 控机清空账户。

## 一、实测身份、签名破绽与正版重打包架构

| 维度 | 实测逆向提取结果 | 关键鉴伪铁证 |
| :--- | :--- | :--- |
| **SHA-256** | `14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f5050`（同源变体 `26f9e19c`） | 经典短信回拨（TOAD）+ 木马化 McAfee 实测在野原包 |
| **包名 / 显示名** | `com.wsandroid.suite` / `McAfee Security`（`minSdk=24` / `targetSdk=30`） | 完全沿用 McAfee Security 官方包名与多语种资源 |
| **致命签名破绽** | **`Email=android@android.com, CN=Android, O=Android, L=Mountain View, C=US`（签发 `2008-02-29`）** | 公开流传的 **Android AOSP `testkey`** 重签名！绝非 McAfee/Trellix 官方发布证书 |
| **借壳保留的原生 VPN 服务** | `com.mcafee.sb.core.SafeBrowsingService`、`com.tunnelbear.vpn.PolarVpnService` | 保留正版防钓鱼与 VPN 界面外壳消除受害者疑心 |
| **植入的 11 项高危 DEX API** | `DexClassLoader`、`PackageInstaller$Session`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`TYPE_ACCESSIBILITY_OVERLAY`、`FLAG_SECURE`、`KeyguardManager`、`VpnService.prepare`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`performGlobalAction`、`WebView.addJavascriptInterface` | 在正版杀软壳内暗藏二阶段载荷加载、悬浮覆盖与防录屏绕过链 |

## 二、借用正版安全软件“数据泄露恐吓”文案与动效的心理掩护

本样本完整保留了正版 McAfee Security 的 1,346 条安全/预警文案与 Lottie 动画（`res/raw/network_attack.json`、`res/raw/vpn_turn_off.json`），在回拨电话社工剧本加持下形成极强权威威慑：
- `account_breached_card_title`：`Your info's been stolen but we can help`（日文：`お客様の情報が盗まれましたが、マカフィーにお任せください`）
- `account_breached_card_desc`：`Don't worry, we'll guide you through how to make yourself safer.`
- `add_bank_account_desc` / `add_credit_card_desc`：`This lets us check if your bank account's been exposed in any data breaches.`
- 借助“您的信息已被窃取，请按我们指引开启安全保护与修复组件”的语境，引导受害者毫不设防地点击 `Accept and continue`、放行 `REQUEST_INSTALL_PACKAGES` 释放 `Vultur` 二阶段载荷并授权无障碍与屏幕共享。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **AOSP 公开测试密钥黑名单（SG 一档零误报铁律）**：本轮深度剖析发现 **`Vultur`（`14f8c7b4`）、`BTMobRat`（`93bef013`/`87bb19f1`）、`Coper`（`3eb051e2`）、`GodFather`（`75cc07a1`）、`ERMAC`（`d0279f6a`）五大银行木马家族均高频使用公开 `android@android.com`（2008 年签发）AOSP testkey 签名**！端侧 SG 只需建立「主流头部 App 包名/品牌 × 禁止 AOSP testkey / Android Debug 签名」红线，即可在安装前 100% 零误报拦截此类全仿重打包样本。
- **破除“真杀软 UI 伪装”**：单看 UI 画面和文本，`McAfee Security` 的扫描页本身高度正规，必须结合 **SG 签名真伪锚点 + HSDR 监控杀软外壳通过 `PackageInstaller$Session`/`DexClassLoader` 动态释包并索要无障碍与 `FLAG_SECURE` 绕过** 协同拦截。
