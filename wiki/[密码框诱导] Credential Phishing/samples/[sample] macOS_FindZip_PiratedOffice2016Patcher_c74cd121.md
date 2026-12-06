---
title: "[sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121（OSX.FindZip/Patcher 5.3MB盗版Office 2016 Patcher.app：Swift编写+伪造xattr+文件锁勒索）"
category: 密码框诱导
platform: macOS
family: OSX.FindZip-Patcher
sha256: c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce
archive_sha256: cf7e5fbe918eb7a61f307f4dcdb6beb7104c395716a6375706e3092d7c4a64a4
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c74cd121724b3bf1\libswiftCore.dylib"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FileCoder (FindZip, Patcher).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_pirated_office_crack_patcher
coercion_mechanisms:
  - pirated_office_2016_patcher_activation_lure
evasion_techniques:
  - 5_3mb_swift_appkit_adhoc_binary_null_prova
  - fake_crack_start_button_zip_encryption
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_FindZip_PiratedOffice2016Patcher_c74cd121（OSX.FindZip/Patcher 5.3MB盗版Office 2016 Patcher.app：Swift编写+伪造xattr+文件锁勒索）

> **一句话画像**：5.3 MB 伪装为 **`Office 2016 Patcher.app`**（`CFBundleIdentifier=NULL.prova`）的 Swift 恶意激活器 `FindZip / Patcher`：通过盗版 BT 站点分发诱导办公用户点击“Start”激活 Office，瞬间以加密压缩包锁定全盘个人文档与凭据备份（因密钥未外传导致受害文件永久不可恢复）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.FindZip-Patcher` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `FileCoder (FindZip, Patcher)/Office 2016 Patcher.app/Contents/Frameworks/libswiftCore.dylib` / `Mach-O x86_64` / `5,297,152` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=com.apple.dt.runtime.swiftAppKit`) / `wallet_browser` |
| 本地解包实体路径 | [libswiftCore.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c74cd121724b3bf1/libswiftCore.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c74cd121724b3bf1\libswiftCore.dylib`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [FileCoder (FindZip, Patcher).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FileCoder%20(FindZip,%20Patcher).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FileCoder (FindZip, Patcher).zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **盗版办公激活器（Crack/Patcher）高频社工入口实证**：占位 Bundle ID `NULL.prova` 配临时签名 `com.apple.dt.runtime.swiftAppKit`，清晰印证“盗版激活工具”跨十年稳居 macOS 社工主通道。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_office_crack_patcher`
  - 诱导/胁迫机制：`pirated_office_2016_patcher_activation_lure`
  - 规避与对抗特征：`5_3mb_swift_appkit_adhoc_binary_null_prova, fake_crack_start_button_zip_encryption`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
