---
title: "[sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0（GoSorry动态库劫持窃密实样liboptimizer.dylib：10.7MB Go恶意dylib+滥用GitHub Raw隐写JPEG拉取二阶段+钥匙串浏览器钱包全窃）"
category: 密码框诱导
platform: macOS/Mach-O
family: GoSorry
sha256: 17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d
archive_sha256: 9dba7dfed664fed8aceac29ac20fcdb8c65d1f41e5bcd3e80d611480c8fcd936
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\17b84ed0f8bdbb66\liboptimizer.dylib"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GoSorry.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_dylib_hijacking_stealer
  - legitimate_github_raw_stego_c2
coercion_mechanisms:
  - trojanized_mac_app_dylib_sideload_lure
evasion_techniques:
  - 10_7mb_golang_liboptimizer_dylib
  - github_raw_jpeg_steganography_stage2
  - ifconfig_me_external_ip_recon
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0（GoSorry动态库劫持窃密实样liboptimizer.dylib：10.7MB Go恶意dylib+滥用GitHub Raw隐写JPEG拉取二阶段+钥匙串浏览器钱包全窃）

> **一句话画像**：极具技术特色的 Go 语言 macOS 动态库劫持窃密实样 **`GoSorry`**（10.7 MB `x86_64` `liboptimizer.dylib`）：不作为独立 App 启动而是以动态库 `liboptimizer.dylib` 形态寄生于被木马化的应用中加载执行，静态直接提取出其滥用 **`raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/89c62c0abaed69184f7a0d779dc0dba9[.]jpg`** 以图片隐写方式拉取二阶段载荷，并借 `ifconfig[.]me` 探测公网 IP 后全量收割 Keychain、浏览器凭据与加密钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `GoSorry` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `GoSorry/liboptimizer.dylib` / `x86_64` / `10,748,064` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `golang` / `keychain, wallet, browser_notes` |
| 本地解包实体路径 | [liboptimizer.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/17b84ed0f8bdbb66/liboptimizer.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\17b84ed0f8bdbb66\liboptimizer.dylib`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [GoSorry.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GoSorry.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GoSorry.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **GitHub Raw JPEG 隐写 + 动态库寄生双规避实证**：直接从二进制常量还原 `raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/...jpg` 及 `keychain`、`AES/DES/RC4` 加密模块，完美衔接本库 Windows `LummaStealer`（Wave 28）与 SVG 样本的“跨平台白域托管二阶段”趋势。
- **零独立弹窗静默运行**：借宿主合法进程加载 `.dylib` 绕过针对主可执行文件的签名白名单监控。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_dylib_hijacking_stealer, legitimate_github_raw_stego_c2`
  - 诱导/胁迫机制：`trojanized_mac_app_dylib_sideload_lure`
  - 规避与对抗特征：`10_7mb_golang_liboptimizer_dylib, github_raw_jpeg_steganography_stage2, ifconfig_me_external_ip_recon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 App 完整性校验中检测被替换或未签名/异常膨胀（10.7 MB Go 运行时）的 `liboptimizer.dylib` 及其内嵌 GitHub Raw 图片 C2 + Keychain/钱包特征。
  - **HSDR（高敏行为识别）**：阻断宿主应用加载异常动态库后请求 `raw.githubusercontent.com` 非业务图片并遍历钥匙串与浏览器数据库。
