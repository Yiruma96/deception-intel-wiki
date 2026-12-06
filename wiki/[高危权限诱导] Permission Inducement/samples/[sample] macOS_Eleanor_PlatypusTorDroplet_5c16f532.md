---
title: "[sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532（Backdoor.MAC.Eleanor：Platypus封装EasyDoc拖拽转换器静默部署Tor洋葱远控与WebShell）"
category: 高危权限诱导
platform: macOS
family: OSX.Eleanor
sha256: 5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad
archive_sha256: 6fe666ed0420e548a8ad177ca3df40fe1d5f7ddd4dfdbd1b99423d7d32c250c7
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5c16f53276cc4ef2\conn"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Eleanor.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_trojanized_utility_droplet
  - macos_tor_hidden_service_backdoor
coercion_mechanisms:
  - free_easydoc_file_converter_app_lure
evasion_techniques:
  - platypus_4_9_shell_droplet_wrapper
  - tor_onion_hidden_service_c2
  - hidden_dot_dropbox_directory
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Backdoor.MAC.Eleanor伪装拖拽式文档转换器EasyDoc上架软件站诱导绕过拦截开启Tor远控与摄像头偷拍案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532（Backdoor.MAC.Eleanor：Platypus封装EasyDoc拖拽转换器静默部署Tor洋葱远控与WebShell）

> **一句话画像**：上架知名 Mac 软件下载站的 `Backdoor.MAC.Eleanor` 实样（`EasyDoc Converter.app`，4.16 MB Tor 主体 `conn`）：使用合法打包器 `Platypus-4.9`（`DropSuffixes=['*']`）封装 Bash 载荷，将 Tor 隐蔽服务藏匿于 `/Users/$USER/Library/.dropbox/sync/hs/hostname` 并将生成的 `.onion` 地址加密推送至 Pastebin 供远控接管。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad` |
| 归档包 SHA-256 | `6fe666ed0420e548a8ad177ca3df40fe1d5f7ddd4dfdbd1b99423d7d32c250c7` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Eleanor` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Eleanor/EasyDoc Converter.app/Contents/Resources/sync/conn` / `4,162,888` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `org.AllFormatsMedia.EasyDocConverter` / `EasyDoc Converter` / `LSUIElement=False` |
| 静态高敏行为命中 | `app_data_harvest, auth_exec_privs, browser_or_wallet_theft, dns_or_proxy_hijack, installer_or_dmg_wrapper, launchd_persist, remote_stage_fetch` |
| 本地解包实体路径 | [conn](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c16f53276cc4ef2/conn) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5c16f53276cc4ef2\conn`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Eleanor.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Eleanor.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Eleanor.zip`) |
| 挂载主事件档案 | [[[事件] Backdoor.MAC.Eleanor伪装拖拽式文档转换器EasyDoc上架软件站诱导绕过拦截开启Tor远控与摄像头偷拍案]] |

## 2. 实际攻击手法与静态逆向实证

- **Platypus 封装 + 仿 Dropbox 隐藏洋葱服务实证**：`AppSettings.plist` 完整保留 `Creator: Platypus-4.9`、`ScriptInterpreter: /bin/sh`；`check_hostname` 脚本读取 `.dropbox/sync/hs/hostname`，配合 4.16 MB Tor 二进制 `conn` 绕过入站防火墙。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_utility_droplet, macos_tor_hidden_service_backdoor`
  - 诱导/胁迫机制：`free_easydoc_file_converter_app_lure`
  - 规避与对抗特征：`platypus_4_9_shell_droplet_wrapper, tor_onion_hidden_service_c2, hidden_dot_dropbox_directory`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
