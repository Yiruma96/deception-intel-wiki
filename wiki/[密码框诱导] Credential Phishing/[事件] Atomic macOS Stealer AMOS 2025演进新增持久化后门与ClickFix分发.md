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
- [[samples/[sample] macOS_202610_LummaStealer_FatMachO_811KB_ZeroPlaintextCpp_e58caff4|macOS 2026-10 LummaStealer（首次入库 macOS 跨平台版本）811 KB C++ Fat Mach-O（零明文编译期全加密 + 无 Entitlements 实样）]]（`2026-10-31` | `macOS` | `e58caff40b30`）
- [[samples/[sample] macOS_202612_AmosStealer_FatMachO_ForgedXcodeTestmanagerdEntitlements_35e6ce79|macOS 2026-12 AMOS Stealer 723 KB 通用 Fat Mach-O（内嵌伪造/挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist 实样）]]（`2026-12-02` | `macOS` | `35e6ce79109d`）
- [[samples/[sample] macOS_202606_AmosStealer_FanaveBin_750KB_Mid2026_FatMachO_f284297b|macOS 2026-06 AmosStealer 年中迭代体 Fanave.bin（750 KB 全加密 C++ 胖二进制 + 内嵌 Plist 纵向对照实样）]]（`f284297b7bf5` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202612_AmosStealer_723KB_CppFatMachO_EmbeddedPlist_eb858336|macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明 + 零明文 C2 实样）]]（`eb858336090d` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202612_AMOS_515MB_Base64Padded_DsclTccCurl_MachO_76ead2b7|macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（dscl 密码验真 + TCC/curl/zsh 全套原语实样）]]（`76ead2b7aeae` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202608_AtomicStealer_MdworkerShared_SpotlightSpoof_FatMachO_ec0d13eb|macOS 2026-08 AtomicStealer 冒充系统 Spotlight 守护进程 mdworker_shared（全加密无明文 C++ 胖二进制实样）]]（`ec0d13eb92a2` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202612_AmosStealer_CppFatMachO_EncryptedStrings_DirCrawler_c69dfd8e|macOS 2026-12 AmosStealer C++ 通用胖二进制 Mach-O（全编译期字符串加密 + std::filesystem 递归遍历窃密实样）]]（`c69dfd8e46eb` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202612_AMOS_UniversalFatMachO_495MB_Base64Pad_dscl_1dccd851|macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀载荷 + dscl/TCC/curl 全架构窃密实样）]]（`1dccd851525d` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202611_MacSync_Zsh_GzipBase64_FilelessCurlOsascript_cd86aee4|macOS 2026-11 MacSync .zsh 窃密器（Gzip+Base64 脱壳 + curl | osascript 无文件云端流式弹窗实样）]]（`cd86aee4882b` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_20261206_48MB_Base64Padded_UniversalFat_b6fb9958|macOS 2026-12-06 AMOS 4.8MB 大体量加密块填充 Universal Fat 实样（b6fb9958）]]（`b6fb99589ce2`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AmosStealer_GoRewrite_ARM64_UploadPayload_202609_08cd5eae|macOS 2026-09 Go 语言重写版 AmosStealer Apple Silicon ARM64（osascript 假密码框 + 钱包/FDA 诱导 + 107[.]189[.]27[.]223 实样）]]（`08cd5eaea6bf`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AmosStealer_FullStack_Keychain_Sudo_DMG_202503_7b380357|macOS AmosStealer 全栈窃密 DMG（2025-03 解压直证 osascript + xattr + sudo + 钱包窃取）]]（`7b3803579334`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953|[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）]]（`sha256:22dc8953d4ce` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023|[sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023（2026-04-07 AMOS 15.55MB超级膨胀双架构实样helper：体量扩增30倍+Ad-Hoc setup签名+全量静态脱敏对抗查杀）]]（`sha256:5d52202388cd` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f|[sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）]]（`sha256:ffe7215f535e` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701|[sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28MB膨胀双架构实样update：Ad-Hoc伪装电商促销名bigdeals+全量隐藏明文C++窃密）]]（`sha256:e52dd70113d1` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e|[sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e（2025-10-09 AMOS被黑站点nerwica[.]org投递update双架构实样：479KB C++ Universal Fat+Ad-Hoc setup签名）]]（`sha256:d266c16e4cb4` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e|[sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e（2025-02-26 AMOS虚构办公协作软件TaskTrackr.dmg：636KB无公证DMG借求职面试/项目协作诱骗Mac员工运行窃密）]]（`sha256:b0ce991e5088` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239|[sample] macOS_AMOS_2025Jul_TradingViewHomoglyph_Tradlngvlew_8bfdd239（2025-07-07 AMOS双字母同形域名tradlngvlew[.]com投毒T_View-desktop.dmg：瞄准金融加密交易员窃取钥匙串与钱包）]]（`sha256:8bfdd239da69` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2026Dec_KextToolNimUniversalFat_48ef6835|[sample] macOS_AMOS_2026Dec_KextToolNimUniversalFat_48ef6835（2026-12-06 最新AMOS Universal Fat窃密木马：伪装kext-tool-2.0.177内核扩展工具+Nim/Clang编译+Ad-Hoc临时签名）]]（`sha256:48ef6835a267` · 本地实样已落盘）
- [[samples/[sample] macOS_FullHouse_AdhocMacImplant_081804b4|[sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84MB临时签名macOS跨平台窃密与远控植入体）]]（`sha256:081804b491c7` · 本地实样已落盘）
- [[samples/[sample] macOS_MB_AdhocGetKeyStealer_d998de6e|[sample] macOS_MB_AdhocGetKeyStealer_d998de6e（36KB极简临时签名macOS凭据提取工具getkey：ad-hoc签名轻量化密钥窃取模块）]]（`sha256:d998de6e4063` · 本地实样已落盘）
- [[samples/[sample] macOS_Kitty_ARM64Keychain_33f0387e|[sample] macOS_Kitty_ARM64Keychain_33f0387e（Purrglar/Kitty原生Apple Silicon ARM64钥匙串与浏览器凭据窃密件）]]（`sha256:33f0387ea327` · 本地实样已落盘）
- [AMOS (`CoreImageAgent-1.4.137` / `3a1ef9d0`) — 2026-12-06 6.7MB通用胖二进制Mach-O仿冒Apple守护进程与Ad-Hoc签名实测逆向](samples/[sample]%20AMOS_CoreImageAgent_3a1ef9d0.md)
- [[[sample] AMOS_Stage1ZshAES_06eb5acf]] — 2026-12-06 最新 AMOS 第一阶段 Zsh 加载器（3,004 B），伪装成正常客户端更新记账脚本，通过八进制/拼接隐藏 `xxd`/`openssl`/`gunzip` 并将 6 段 AES-128-CTR 密文在内存中动态算钥解密执行，静态全文零敏感关键词。
- [[[sample] MacLoader_SignedOkanAtakol_06c74829]] — 76 KB Universal Fat macOS 载荷，持有真实有效苹果开发者签名 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 与伪装标识 `co.runtime.helper.b3f9a2`，直接绕过 Gatekeeper 校验后清除隔离属性并从 `gatemaden[.]space` 拉取二阶段窃密与假密码弹窗载荷。
- [[[sample] AMOS_ComAppleHelper_78642c46]] — 2026-12-06 最新 AMOS 原生二进制（6.83 MB Universal Fat），在 Ad-Hoc 临时签名中直接伪造苹果官方命名空间标识 `com.apple.helper`，主体内嵌大段高熵 Base64 加密载荷块规避静态明文规则。
- [[[sample] MacStealer_EsbuildNode9Hit_d72c1c75]] — 1.30 MB esbuild 打包的 Node.js macOS 全栈窃密载荷，静态一次性命中 9 项高敏行为（`osascript` 隐藏密码弹窗、钥匙串转储、浏览器/钱包窃取、`sudo -S` 提权、清除隔离标志与 LaunchAgents 持久化），指向公网 IP `208[.]76[.]223[.]59/p2p` 与 `217[.]69[.]11[.]99/env/...`。
- [[[sample] AMOS_RandomizedAppleScript_397ee604]] — 37.1 KB 自动化混淆的 AMOS AppleScript 窃密脚本，将全部函数与变量替换为 20 位随机数字标识符（如 `f6683471307722975187`）并以字符串拼接喂给 `osascript -e 'run script ...'`，涵盖假密码框、钥匙串、浏览器/钱包、持久化与 `sudo -S` 八维窃密链。
- [[[sample] MacStealer_SignedUPXGoldenPDF_2bbf495c]] — 993 KB x86_64 macOS 窃密器罕见叠加三重规避：**持有有效苹果开发者证书 `Cameron Oreglia (2WC2M4GJJ3)`**、**UPX 二进制加壳**（暴露 `upx.sf.net` 与压缩态 `/usr/lib/dy...`）以及伪装 PDF 工具的 `com.golden.pdf` 标识，内含浏览器/钱包窃取逻辑。
- [[[sample] AMOS_TradingViewSysPrefDialog_ce3c57e6]] — 真实 Objective-See `AtomicStealer.zip` 实测二进制（`Trading View`，`ce3c57e6c025`），静态直接提取出完整伪造 AppleScript 弹窗原文 `display dialog "macOS needs to access System settings..." with title "System Preferences" with icon file "System:Library:CoreServices:..."`，叠加 `dscl` 验密、钥匙串与钱包收割六大特征。
- [[[sample] MacStealer_AppleAppOsascript_c802c94d]] — 785 KB Universal Fat macOS 窃密载荷，Ad-Hoc 标识伪装为 `AppleApp-5555...`（零苹果证书），加密大部分字符串仅残留 `osascript` 调用入口用于在运行期唤起系统假密码弹窗。
