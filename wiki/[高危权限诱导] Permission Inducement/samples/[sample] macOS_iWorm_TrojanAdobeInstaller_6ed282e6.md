---
title: "[sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6（OSX.iWorm木马化Adobe安装器核心载荷：UPX加壳+AuthorizationExecuteWithPrivileges提权+LaunchDaemons）"
category: 高危权限诱导
platform: macOS
family: OSX.iWorm
sha256: 6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6
archive_sha256: ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ed282e6e54ccbec\0"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\iWorm.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_trojanized_pirated_adobe_installer
  - macos_admin_privesc_botnet
coercion_mechanisms:
  - pirated_adobe_photoshop_install_wizard_password_prompt
evasion_techniques:
  - upx_packed_macho_bundled_with_legit_adobe_dylibs
  - reddit_search_dead_drop_c2
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6（OSX.iWorm木马化Adobe安装器核心载荷：UPX加壳+AuthorizationExecuteWithPrivileges提权+LaunchDaemons）

> **一句话画像**：感染逾 1.7 万台 Mac 的著名僵尸网络 `OSX.iWorm` 恶意核心实样（177 KB 无签名 UPX 壳二进制，从混杂合法 `AdobePIM.dylib` 的木马化 `Install.app` 中精准分离）：借盗版 Adobe 安装向导触发 `AuthorizationExecuteWithPrivileges` 索密提权，随后写入系统级 `LaunchDaemons` 并独创以 Reddit 帖子搜索作为死信箱寻址 C2。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6` |
| 归档包 SHA-256 | `ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.iWorm` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `iWorm/Install.app/Contents/MacOS/0` / `177,044` 字节 |
| 载荷形态 / 签名链 | `Mach-O Mach-O` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.adobe.AAM.AdobeUpdaterInventoryFramework` / `UpdaterInventory` / `LSUIElement=None` |
| 静态高敏行为命中 | `auth_privesc, launchd` |
| 本地解包实体路径 | [0](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ed282e6e54ccbec/0) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ed282e6e54ccbec\0`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [iWorm.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/iWorm.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\iWorm.zip`) |
| 挂载主事件档案 | [[[事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案]] |

## 2. 实际攻击手法与静态逆向实证

- **真假混合安装包（Trojanized Installer）经典实证**：包内刻意保留真实签名 `AdobePIM.dylib` 提升可信度，恶意主体则用 UPX 加壳隐藏，要求 `SG` 对 `.app` 包内**所有可执行体与脚本**逐一验签而非仅检主签名。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_pirated_adobe_installer, macos_admin_privesc_botnet`
  - 诱导/胁迫机制：`pirated_adobe_photoshop_install_wizard_password_prompt`
  - 规避与对抗特征：`upx_packed_macho_bundled_with_legit_adobe_dylibs, reddit_search_dead_drop_c2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
