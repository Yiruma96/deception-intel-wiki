---
title: "[sample] macOS_Flasfa_PythonGetpassPersist_d852ee72（Flasfa Python macOS窃密后门：内置getpass交互索密与/Users/Shared/update.py持久化）"
category: 密码框诱导
platform: macOS
family: Flasfa
sha256: d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff
archive_sha256: 462942d3c3a3cbec35dce4efa7456b0fbea197942e954f1c8176455ef954b878
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d852ee72d27509a2\Flasfa.py"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Flasfa (FlsplyDp).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_python_cli_password_prompt
  - macos_launchagent_persistence
coercion_mechanisms:
  - getpass_terminal_password_prompt
evasion_techniques:
  - python_source_payload_in_users_shared
  - launchd_plist_auto_restart
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Flasfa_PythonGetpassPersist_d852ee72（Flasfa Python macOS窃密后门：内置getpass交互索密与/Users/Shared/update.py持久化）

> **一句话画像**：26.8 KB Python 跨平台后门 `Flasfa.py`（Telus 披露）：利用 Python `getpass` 交互式采集目标口令（`Password for %s:`），向 `/Users/Shared/update.py` 写入持久脚本并配置 `LaunchAgents` plist 长期回连 `mac[.]update[.]zyns[.]com`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff` |
| 归档包 SHA-256 | `462942d3c3a3cbec35dce4efa7456b0fbea197942e954f1c8176455ef954b878` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `Flasfa` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Flasfa (FlsplyDp)/Flasfa.py` / `26,829` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `launchd_persist` |
| 本地解包实体路径 | [Flasfa.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d852ee72d27509a2/Flasfa.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d852ee72d27509a2\Flasfa.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Flasfa (FlsplyDp).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Flasfa%20(FlsplyDp).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Flasfa (FlsplyDp).zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **终端 `getpass` 交互式索密特征**：脚本内嵌 `update_sh`、`update_plist` 模板与 `password = getpass.` 交互采集逻辑，说明终端级口令诱骗早在 Python 脚本时代即与 LaunchAgent 驻留深度绑定。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_python_cli_password_prompt, macos_launchagent_persistence`
  - 诱导/胁迫机制：`getpass_terminal_password_prompt`
  - 规避与对抗特征：`python_source_payload_in_users_shared, launchd_plist_auto_restart`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
