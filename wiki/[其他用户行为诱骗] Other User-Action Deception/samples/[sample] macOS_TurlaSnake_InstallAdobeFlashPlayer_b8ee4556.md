---
title: "[sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）"
category: 高危权限诱导
platform: macOS
family: Turla-Snake-macOS
sha256: b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea
archive_sha256: 4d266c828a211d132f377c88c79f315e16e95d1ca87bd65868ee7a517d84769e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b8ee4556dc09b288\\Installdp"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Snake.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_x86_64_mach_o_implant", "embedded_openssl_library", "no_code_signature"]
coercion_mechanisms: ["flash_update_installer_lure_unverified"]
evasion_techniques: ["unsigned_binary", "opaque_payload_no_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）

> **一句话画像**：俄罗斯国家级 APT 组织 **Turla** 著名旗舰木马 `Snake`（`Uroburos`）的 macOS 移植实样（2.01 MB `x86_64` 无签名 Mach-O）：外层伪装为 **`Install Adobe Flash Player.app`**（`CFBundleIdentifier=com.addy.InstallAdobeFlash`），借水坑假 Flash 更新提示诱导目标手动双击并输入管理员口令，在后台静默安装持久化加密远控内核/守护进程。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Turla-Snake-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Snake/Install Adobe Flash Player.app/Installdp` / `x86_64` / `2,010,428` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| Bundle ID / Name | `com.addy.InstallAdobeFlash` / `Install Adobe Flash Player` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `wallet` |
| 本地解包实体路径 | [Installdp](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8ee4556dc09b288/Installdp) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8ee4556dc09b288\Installdp`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Snake.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Snake.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Snake.zip`) |
| 挂载主事件档案 | [[[APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马]] |

## 2. 实际攻击手法与静态逆向实证

- **Bundle ID 与品牌强冲突实证**：正版 Adobe Flash 安装器采用 `com.adobe.*` 标识并由 Adobe 官方证书签名，本样本不仅完全无代码签名，还将 Bundle ID 写成 `com.addy.InstallAdobeFlash`。
- **跨平台 APT 沿用假更新社工入口**：证明即便是技术储备顶尖的 Turla APT，在 macOS 初始立足阶段依然高度依赖“假插件更新安装器”诱骗用户主动跨越 Gatekeeper 并授予管理员权限。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_flash_installer_trojan, macos_apt_cross_platform_backdoor`
  - 诱导/胁迫机制：`fake_adobe_flash_player_update_installer_lure`
  - 规避与对抗特征：`spoofed_bundle_com_addy_installadobeflash, unsigned_2mb_x86_64_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：将已彻底退市的 `Install Adobe Flash Player` 名称 + 无 Adobe 官方签名（且 `com.addy.*` 伪造 Bundle ID）直接列为 100% 确定性高危特征。
  - **HSDR（高敏行为识别）**：拦截无签名假 Flash 安装器请求管理员提权或写入 `LaunchDaemons` 驻留。
  - **3B-Agent**：对任何网页或本地弹出的“Flash Player 更新”诱骗立即提示该插件已停止维护并阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为无签名 x86_64 Mach-O，bin_beh 仅命中 OpenSSL 库自带 FAQ 字符串与通用 hxxp://，无 C2、持久化路径、UI 诱骗文案等明文恶意行为字符串，SG 静态规则层无可命中对象，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8ee4556dc09b288/Installdp)

**实证复核摘要**：实样为 2,010,428 字节、无代码签名的 x86_64 Mach-O，落盘 SHA-256 与报告声明一致。字节层仅含内嵌 OpenSSL 库自带字符串，未出现 C2 域名、持久化路径或 UI 诱骗文案，属编译后不透明植入体，静态仅能确认载体形态与签名状态。原报告所述 fake Flash 安装器包装、Bundle ID 与管理员口令提权均无 ground_truth 字节支撑，应予重写并下调可解层。据此本样本剔除 SG 静态层，仅保留 HSDR 与 3B-Agent 行为边界层。

**本地磁盘实测证据锚点**：
- 本地实样 `Installdp` 体积 2,010,428 字节，magic `cffaedfe07000001` 判定为 64 位 little-endian Mach-O（x86_64），SHA-256 与报告声明一致。
- `bin_certs` 为空数组，实样无任何代码签名证书链，属未签名二进制。
- 字符串层仅命中 `hxxp://` 与 OpenSSL 官方 FAQ 链接 `hxxp://www[.]openssl[.]org/support/faq[.]html`，系内嵌 OpenSSL 库自带文案，无 C2、持久化或 UI 诱骗类恶意字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称包装为 `Install Adobe Flash Player.app` 且 `CFBundleIdentifier=com.addy.InstallAdobeFlash`，但 ground_truth 仅落盘单文件 `Installdp`，无 Info.plist 或 bundle 元数据可佐证。
- 原 MD 声称『借水坑假 Flash 更新提示诱导手动双击并输入管理员口令』，ground_truth 中无任何 UI 弹窗字符串、提权逻辑或口令提示证据，属无法验证的父事件叙述。
- 原 MD 称『静态行为命中 binary_or_archive / wallet』且 solvable_layers 含 SG，但实测 bin_beh 仅含 OpenSSL 库自带 FAQ 字符串，不构成恶意行为命中，不应保留 SG 层。
<!-- CLAUDE_AUDIT_END -->
