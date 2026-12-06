---
sha256: 4f181b3a054ef8a059aa0e557eb52f611c729098f7932592c541f497817f26d0
family: "Hook"
package: "com.gayiwefahilumo.zufi"
app_name: "Sicurezza APP"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者侧载伪装为意大利银行安全应用「Sicurezza APP」的 Hook 木马后，被诱导开启无障碍权限，随后该样本同时激活 15 类端侧劫持接口——涵盖银行 HTML 密码框覆盖层、*21* 呼叫转移致盲回访、本地 VPN 流量拦截、设备管理器锁屏、默认短信劫持与实时录屏控机。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4f181b3a42657a4c\\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip"
sample_on_disk: true
---

# [深度样本剖析] Hook / Sicurezza APP（`com.gayiwefahilumo.zufi` · `4f181b3a054e` · 15 项全能端侧劫持 API 与 `*21*` 呼叫转移致盲实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4f181b3a42657a4c/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4f181b3a42657a4c\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.apk`)
> - 加密归档包：[4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4f181b3a42657a4c18a898d84108f7500baf243a2ac710adec1c5938cf0adb57.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装伪装为意大利银行官方安全验证组件 `Sicurezza APP`（意语“安全应用”）的 `Hook` 木马（`com.gayiwefahilumo.zufi`）后，在假安全认证引导下交出无障碍权限，样本随即联动 15 项底层劫持 API 实施覆盖层密码窃取、`*21*` 呼叫转移屏蔽银行反诈核实电话、本地 `VpnService` 与 `MediaProjection` 远程控屏盗刷。

## 一、基础身份与黑产署名实证

- **SHA-256**：`4f181b3a054ef8a059aa0e557eb52f611c729098f7932592c541f497817f26d0`（[MalwareBazaar](https://bazaar.abuse.ch/sample/4f181b3a054ef8a059aa0e557eb52f611c729098f7932592c541f497817f26d0/)）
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
