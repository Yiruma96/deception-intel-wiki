---
sha256: 4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57
family: "Hook"
package: "com.gayiwefahilumo.zufi"
app_name: "Sicurezza APP"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者侧载伪装为意大利银行安全应用「Sicurezza APP」的 Hook 木马后，被诱导开启无障碍权限，随后该样本同时激活 15 类端侧劫持接口——涵盖银行 HTML 密码框覆盖层、*21* 呼叫转移致盲回访、本地 VPN 流量拦截、设备管理器锁屏、默认短信劫持与实时录屏控机。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\4f181b3a42657a4c\\\\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
attack_surface: ["android banking trojan", "app impersonation"]
coercion_mechanisms: ["fake security app lure", "accessibility onboarding"]
evasion_techniques: ["commercial packer/hardening", "unparseable dex"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Hook / Sicurezza APP（`com.gayiwefahilumo.zufi` · `4f181b3a054e` · 15 项全能端侧劫持 API 与 `*21*` 呼叫转移致盲实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4f181b3a42657a4c/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4f181b3a42657a4c\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk`)
> - 加密归档包：[4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装伪装为意大利银行官方安全验证组件 `Sicurezza APP`（意语“安全应用”）的 `Hook` 木马（`com.gayiwefahilumo.zufi`）后，在假安全认证引导下交出无障碍权限，样本随即联动 15 项底层劫持 API 实施覆盖层密码窃取、`*21*` 呼叫转移屏蔽银行反诈核实电话、本地 `VpnService` 与 `MediaProjection` 远程控屏盗刷。

## 一、基础身份与黑产署名实证

- **SHA-256**：`4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57`（[MalwareBazaar](https://bazaar.abuse.ch/sample/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57/)）
- **包名 / 显示名**：`com.gayiwefahilumo.zufi` / `Sicurezza APP`
- **构建者署名痕迹**：实测 `resources.arsc` 中直接检出改包作者/销售商署名资源键 **`@TH3HARRY`**（值 `Navigate home`），属于典型 Telegram 地下渠道定制编译版 `Hook` MaaS 样本。

## 二、DEX 实测 15 项全能端侧劫持 API 清单（单包覆盖 A1–A8 几乎全谱系）

本次深度扫描在本样本 DEX 中一次性命中 **15 项**高危权限与强迫交互 API，是极罕见的“全能型移动银行木马”活体样本：
1. **无障碍全权操控（A1）**：`getRootInActiveWindow`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`dispatchGesture`、`performGlobalAction`。
2. **银行覆盖层与锁屏窃密**：`WebView.addJavascriptInterface`（注入意大利/欧洲银行与 Google Pay 仿冒登录框及卡片 PIN 覆盖层）+ `KeyguardManager`（锁屏态与解锁凭据窃取）。
3. **阻断反核实与全通道验证码截流（A4 / A7）**：
   - **`*21*` USSD 无条件呼叫转移**：后台拨打 `*21*<攻击者号码>#`，将银行人工反诈核实回电直接转接或屏蔽；
   - **`ACTION_NOTIFICATION_LISTENER_SETTINGS`**（通知栏 OTP 拦截）+ **`ROLE_SMS` / `ACTION_CHANGE_DEFAULT`**（申请成为默认短信应用全面隐藏并转发验证短信）。
4. **防卸载锁机与流量/屏幕全面控制（A3 / A6 / A8）**：
   - **`DevicePolicyManager.lockNow`**（设备管理器远程锁屏）；
   - **`android.net.VpnService`**（本地 VPN 流量隧道/安全上报屏蔽）；
   - **`createScreenCaptureIntent` (`MediaProjection`) + `createVirtualDisplay`**（实时远程 VNC 控屏同机欺诈）。

## 三、端侧检测智能体落地判据

- **“多通道隔离 + 覆盖层”协同阻断（HSDR + 3B Agent）**：当非官方银行签名的 `Sicurezza APP` 申请无障碍后，紧接着尝试在后台触发 `*21*` USSD 呼叫转移、默认短信角色（`ROLE_SMS`）、本地 `VpnService` 或 `MediaProjection` 录屏中的任意两项组合时，属于典型设备端接管（ODF）级联行为链，应立即强制终止无障碍服务并弹窗预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — APK 含 1 个 classes.dex，但被 4 架构 libnp_protect_res.so 类商业加固包裹且解析报错，静态无法核实任何密码框/覆盖层行为，按静态边界不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//4f181b3a42657a4c//4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk)

**实证复核摘要**：该样本为伪装意大利银行安全应用「Sicurezza APP」的 Android Hook 系木马包，哈希与包结构元数据已实测一致，但 dex 被商业加固包裹、APK 解析报错，行为验证止步于静态边界。按实测无任何 UI 密码框证据，应从「密码框诱导」重分类为静默窃密/投递子轨，覆盖层劫持主张需动态环境复核。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致（4f181b3a…），APK 实测 2,284,454 字节、362 个入口，含 1 个 classes.dex 与 libnp_protect_res.so（arm64-v8a/armeabi-v7a/x86/x86_64）加固库
- ground_truth 显示 html_assets 为空、无证书文件，APK 解析失败，故银行 HTML 覆盖层与密码框窃取无法静态核实

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称「银行 HTML 密码框覆盖层」，但 ground_truth.html_assets 为空且样本带 CRED_NO_OVERLAY 标记，UI 密码框无实测依据
- MD 声称 15 类端侧劫持接口（呼叫转移 *21*、VPN 拦截、短信劫持等），但 APK 解析报错 'That compression method is not supported'、dex 不可解析，无任何可验证行为串
<!-- CLAUDE_AUDIT_END -->
