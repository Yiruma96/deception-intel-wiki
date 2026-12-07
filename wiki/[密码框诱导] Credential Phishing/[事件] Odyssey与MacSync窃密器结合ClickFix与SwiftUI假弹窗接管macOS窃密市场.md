---
title: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2026-06"
tactics: ["Credential Access", "Execution"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场

## 1. 事件摘要与核心载体
Jamf 与 Huntress 持续追踪发现，AMOS 退出后 Odyssey（2026 上半年占 macOS 窃密检出量 62.7%）与 MacSync（六阶段 Stealer+RAT）迅速主导生态，高频结合 ClickFix 终端粘贴及假冒 Claude Code 下载页分发，借助原生 SwiftUI 伪装窗与 `dscl` 校验窃取密码与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 通过 ClickFix 网页指令粘贴或仿冒热门 AI 工具（如 Claude Code）下载页诱导执行 → 2. 启动原生 SwiftUI 伪装界面（如 Technician Panel）后台拉取远程脚本 → 3. 弹出假 Application Helper 密码框经 `dscl` 校验并落盘隐藏密码文件 → 4. 窃取浏览器 Cookie、凭据与钱包并维持远控。

## 3. 权威披露原话与诱骗信号
> If a previously stored password file (.pwd) isn't found, it falls back to prompting the user with a fake “Application Helper” dialog. This prompt uses dscl . authonly to verify the password against the local directory.

## 4. 3B Agent 端侧防御与检测要点
结合本库 `[[[样本] macOS行为1B-自绘与跨平台框架假密码框UTG空文本对抗（实测样本与比例分析）]]`，对 SwiftUI/自绘假密码框与 ClickFix `curl | sh` 链路同步实施二档视觉与命令拦截。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202510_OdysseyStealer_Launcher_AppleHFS_CompressedDMG_fb6c9a88|macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg（283 KB HFS 压缩镜像载体 + 绕过 Gatekeeper 诱骗终端/拖拽执行窃密实样）]]（`2025-10-13` | `macOS` | `fb6c9a88868e`）
- [[samples/[sample] macOS_202610_MacSync_Zsh_YouthfulIntelligence_SharedApiKey_93e784fd|macOS 2026-10 MacSync .zsh 窃密器（跨活动共享 api-key 实证 + youthfulintelligence.com 云端流式 osascript 实样）]]（`93e784fdb589` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202612_MacSync_NativeObjCMachO_WaaakoLauncher_XUploadToken_4a7c2ec2|macOS 2026-12 MacSync 原生 Objective-C Mach-O 启动器 waaakoinstaller_launcher（175 KB + X-Upload-Token + /tmp/.agent-curl 实样）]]（`4a7c2ec21e4e` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202510_OdysseyStealer_LauncherDMG_276KB_UDIF_koly_4670b878|macOS 2025-10 OdysseyStealer 完整磁盘镜像 Launcher.dmg（276 KB UDIF koly 镜像配对全加密 C++ Launcher 实样）]]（`4670b878a898` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202601_MacSync_FakeWeb3Game_OathboundLegends_UDIF_DMG_cbe6067a|macOS 2026-01 MacSync 伪造独立/Web3 游戏镜像 oathBound.dmg（113 KB UDIF koly 镜像封装 OathboundLegends 实样）]]（`cbe6067a9e1a` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_202510_OdysseyStealer_Launcher_CppFatMachO_ZeroPlaintext_eb901e83|macOS 2025-10 OdysseyStealer（首次入库家族）Launcher 184 KB C++ 通用胖二进制窃密器实样]]（`eb901e83388f` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_UniversalFat_Native_Libcurl_Infostealer_202510_b9ef067f|macOS 2025-10 极简 66KB Universal Fat 原生 libcurl 表单窃密载荷实样（b9ef067f）]]（`b9ef067ffa09`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_CloudChat_Go_Trojanized_Telegram_Wallet_Stealer_b3dcc551|macOS CloudChat（Objective-See 5.47MB Go 木马化 Telegram 客户端窃密与剪贴板劫持实样）]]（`b3dcc551d655`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8|[sample] macOS_OdysseyStealer_2025Oct_V1LauncherDMG_70dfe7b8（2025-10-13 OdysseyStealer v1 Launcher.dmg实样：285KB无公证极简DMG容器配合假验证与密码框窃密）]]（`sha256:70dfe7b8c2b4` · 本地实样已落盘）
- [[samples/[sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395|[sample] macOS_MacSync_2026Apr_2MBArchiveStealer_23026395（2026-04-23 MacSync 2.03MB压缩归档实样：绕开DMG查杀以ZIP容器投递多阶段macOS密码与钱包窃密载荷）]]（`sha256:2302639595cb` · 本地实样已落盘）
- [[samples/[sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736|[sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）]]（`sha256:3fa5c736efc5` · 本地实样已落盘）
- [[samples/[sample] macOS_RustyPages_SolanaDDR_ARM64_5cee6368|[sample] macOS_RustyPages_SolanaDDR_ARM64_5cee6368（ARM64 Rust窃密加载器RustyPages：xattr清隔离+Solana区块链主网RPC死信箱寻址C2）]]（`sha256:5cee6368c6a9` · 本地实样已落盘）
- [[samples/[sample] macOS_ShadeStager_2026ARM64_7e8003be|[sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）]]（`sha256:7e8003bee928` · 本地实样已落盘）
- [[samples/[sample] macOS_MacC_CyrillicOKDialog_37364c17|[sample] macOS_MacC_CyrillicOKDialog_37364c17（Mac.c窃密加载器：假系统不兼容+西里尔字母ОК停止图标密码窗与云端AppleScript）]]（`sha256:37364c17e1be` · 本地实样已落盘）
- [[samples/[sample] macOS_Phexia_DualDDRCheckPwd_7a8fc48c|[sample] macOS_Phexia_DualDDRCheckPwd_7a8fc48c（2025年末Phexia窃密木马：dscl本地验密脚本+Steam与Telegram双死信箱解析C2）]]（`sha256:7a8fc48ce4df` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `MacSync` / `stage3_93f095b9.applescript` | `93f095b96d962f0a...` | 2026-11 实测 106 KB 源码：AppleScriptObjC 原生 `NSAlert+NSSecureTextField` + ASCII 混淆 + 5 段拼接 `dscl` + TCC FDA 深链 + Ledger/Trezor `app.asar` 本地篡改重签 | [查看完整逆向](./samples/%5Bsample%5D%20MacSync_stage3.applescript_93f095b9.md) |

## 5. 权威一手信源
- [Jamf Threat Labs: Uncovering New Insights on Odyssey Infostealer](https://www.jamf.com/blog/signed-and-stealing-uncovering-new-insights-on-odyssey-infostealer/)
- [Huntress: Reverse Engineering MacSync Stealer and RAT](https://www.huntress.com/blog/macsync-stealer-rat-reverse-engineering)
- [`[sample] MacSync_AppleLake_M1B-01_f668ba17.md`](./samples/%5Bsample%5D%20MacSync_AppleLake_M1B-01_f668ba17.md) — 2026 实测复合包（`SPAM.zip` 多层 `base64|gunzip|eval` + `AppleLake` DMG + `LockedIcon.icns` 150 秒单按钮 `Continue` 无限循环假密码框 + `dscl . authonly` + Chrome 钥匙串）
- [Odyssey (`ATTActiveArmor` / `873bbc32`) — 2026-12-03 冒充AT&T安全软件+C++编译期模板crypt<37211>解密整段脚本直入system()实测逆向](samples/[sample]%20Odyssey_ATTActiveArmor_873bbc32.md)
- [MacSync (`seohumanoid_curl_loader.zsh` / `4e2698b6`) — 2026-11 Base64+Gzip无文件远程拉取AppleScript弹假密码框与10MB分片外传实测逆向](samples/[sample]%20MacSync_seohumanoid_zsh_4e2698b6.md)
- [[[sample] MacSync_Stage1Zsh_bef7f2a7]] — 2026-10-20 捕获的 MacSync Zsh 加载器（1,440 B），静态解码 `PAYLOAD_m109902004914320` 再次印证与 2026-09 MacStealer、2026-11 MacSync 完全同源的 `daemon_function` + `/tmp/osalogging.zip` 无文件窃密框架。
- [[[sample] MacStealer_JetBrainsPush_00560eae]] — 面向 macOS 开发者的 848 KB Universal Fat 窃密二进制，在 Ad-Hoc 临时签名中伪造知名 IDE 厂商标识 `io.jetbrains.push` 却无任何 JetBrains 合法证书链，静态字符串全面加密以对抗静态扫描。
- [[[sample] Odyssey_ChromeMasterpass_074062fd]] — 2026-10-19 捕获的 Odyssey 窃密器（408 KB Universal Fat，伪装文件名 `chrome`，Ad-Hoc `commandbuild-5555...`），在二进制符号表中罕见明文保留 C++ 函数名 `chrome_masterpass` 与 `telegram`，直接实证其窃取 Chrome 主密钥与 Telegram 会话的内部模块结构。
- [[[sample] Odyssey_BotnetInit_74d7f64f]] — 206 KB 紧凑型 Odyssey Universal Fat Mach-O 载荷（`init`，Ad-Hoc CodeDirectory 竟直白保留构建名 `botnet-555549440a17...`），全串加密仅暴露 `_popen` 符号用于在运行期调用 AppleScript 假密码弹窗与系统信息窃取。
- [[[sample] Odyssey_ATTActiveArmorDMG_9a4b14a7]] — 804 KB Odyssey 磁盘映像投递载体 `ATTActiveArmor.dmg`（与 Wave 9 解剖的 `ATTActiveArmor` Mach-O 形成“完整 DMG 外壳 ↔ 内部二进制”配对实证），冒充美国运营商 AT&T 安全防护工具诱导用户挂载并绕过 Gatekeeper 运行窃密与假密码框。
- [[[sample] MacSync_AppKitAppleScriptObjC_d8ecaaa0]] — 87.5 KB 深度演进的 MacSync 载荷，通过 `use framework "Foundation"` 与 `use framework "AppKit"` 从 AppleScript 直接桥接原生 Cocoa/AppKit 控件绘制高仿系统密码弹窗（绕过传统 `display dialog` 关键字监测），并将 `/tmp/osalogging.zip` 回传至 `seohumanoid[.]com/gate`。
- [[[sample] MacSync_LedgerTrezorSwap_81b40952]] — 27.4 KB 高危害 MacSync AppleScript 实样，在弹出隐藏密码框窃取钥匙串与浏览器外，硬编码 `jmpbowl[.]space/ledger/<sha>` 与 `/trezor/<sha>` 接口，下载木马化 **Ledger Live** 与 **Trezor Suite** 客户端替换本机正版硬件钱包程序以套取 24 词助记词。
- [[[sample] MacSync_NativeCurlDynamicPwd_f80ff072]] — 仅 8,936 字节的极简 x86_64 C/libcurl Mach-O 载荷，明文暴露 MacSync 后端协议三件套：`hxxps://%s/dynamic?txd=%s`、`hxxps://%s/dynamic?txd=%s&pwd=%s` 与 `hxxps://%s/gate`，直接实证攻击链如何将骗取的系统口令回传 C2 并换取定向钥匙串解密脚本。
- [[[sample] MacStealer_CISRussianGeofence_63f6dcab]] — 1,305 字节 Base64+Gzip 封装 Zsh 加载器（`PAYLOAD_d984d529`），静态解码后露出独联体规避铁证注释 `# Debug loader — detect CIS and block with telemetry`，通过读取 `com.apple.HIToolbox.plist` 的 `AppleEnabledInputSources` 检出俄语键盘即自动阻断执行并上报遥测。
