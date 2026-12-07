---
title: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球24国"
date: "2025-08"
tactics: ["Credential Access", "Persistence"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发

## 1. 事件摘要与核心载体
Moonlock 与 Darktrace 2025 年披露 Atomic macOS Stealer（AMOS）已从一次性窃密器升级为内置持久化后门的长期控守木马，结合恶意广告、破解 DMG 与 ClickFix 终端粘贴诱骗绕过 Gatekeeper，通过 `osascript` 假系统密码框窃取开机口令与钥匙串数据。

## 2. 端侧交互行为链（4 阶段）
1. 借恶意广告假 DMG 或 ClickFix 剪贴板终端命令诱导受害者主动执行绕过 Gatekeeper → 2. 弹出高仿 `osascript` 系统密码框骗取明文登录密码 → 3. 解锁钥匙串批量窃取浏览器 Cookie、登录凭据与加密钱包 → 4. 回传控制端并植入持久化后门将受害 Mac 转为长期受控节点。

## 3. 权威披露原话与诱骗信号
> every previously infected machine that receives the updated version transforms from a one-time data theft victim into a persistent node in an attacker-controlled network.

## 4. 3B Agent 端侧防御与检测要点
端侧阻断非系统签名进程或 `osascript` 弹出密码框，结合本库 `[[[样本] macOS行为1A-原生与脚本高仿系统密码框（实测样本与比例分析）]]` 拦截 `dscl` 密码校验链。

## 5. 权威一手信源
- [Moonlock: 2025 macOS Threat Report](https://moonlock.com/2025-macos-threat-report)
- [Darktrace: Atomic Stealer Investigation](https://www.darktrace.com/blog/atomic-stealer-darktraces-investigation-of-a-growing-macos-threat)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_AmosStealer_FullStack_Keychain_Sudo_DMG_202503_7b380357|macOS AmosStealer 全栈窃密 DMG（2025-03 解压直证 osascript + xattr + sudo + 钱包窃取）]]（`7b3803579334`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953|[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）]]（`sha256:22dc8953d4ce` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f|[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）]]（`sha256:ffe7215f535e` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e|[sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e（2025-10-09 AMOS被黑站点nerwica[.]org投递update双架构实样：479KB C++ Universal Fat+Ad-Hoc setup签名）]]（`sha256:d266c16e4cb4` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239|[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）]]（`sha256:8bfdd239da69` · 本地实样已落盘）
- [AMOS (`CoreImageAgent-1.4.137` / `3a1ef9d0`) — 2026-12-06 6.7MB通用胖二进制Mach-O仿冒Apple守护进程与Ad-Hoc签名实测逆向](samples/[sample]%20AMOS_CoreImageAgent_3a1ef9d0.md)
- [[[sample] AMOS_ComAppleHelper_78642c46]] — 2026-12-06 最新 AMOS 原生二进制（6.83 MB Universal Fat），在 Ad-Hoc 临时签名中直接伪造苹果官方命名空间标识 `com.apple.helper`，主体内嵌大段高熵 Base64 加密载荷块规避静态明文规则。
- [[[sample] AMOS_RandomizedAppleScript_397ee604]] — 37.1 KB 自动化混淆的 AMOS AppleScript 窃密脚本，将全部函数与变量替换为 20 位随机数字标识符（如 `f6683471307722975187`）并以字符串拼接喂给 `osascript -e 'run script ...'`，涵盖假密码框、钥匙串、浏览器/钱包、持久化与 `sudo -S` 八维窃密链。
- [[[sample] AMOS_TradingViewSysPrefDialog_ce3c57e6]] — 真实 Objective-See `AtomicStealer.zip` 实测二进制（`Trading View`，`ce3c57e6c025`），静态直接提取出完整伪造 AppleScript 弹窗原文 `display dialog "macOS needs to access System settings..." with title "System Preferences" with icon file "System:Library:CoreServices:..."`，叠加 `dscl` 验密、钥匙串与钱包收割六大特征。
- [[[sample] MacStealer_AppleAppOsascript_c802c94d]] — 785 KB Universal Fat macOS 窃密载荷，Ad-Hoc 标识伪装为 `AppleApp-5555...`（零苹果证书），加密大部分字符串仅残留 `osascript` 调用入口用于在运行期唤起系统假密码弹窗。
