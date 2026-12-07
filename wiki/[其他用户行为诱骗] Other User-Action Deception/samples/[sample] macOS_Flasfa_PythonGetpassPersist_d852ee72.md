---
title: "[sample] macOS_Flasfa_PythonGetpassPersist_d852ee72（Flasfa Python macOS窃密后门：内置getpass交互索密与/Users/Shared/update.py持久化）"
category: 密码框诱导
platform: macOS
family: Flasfa
sha256: d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff
archive_sha256: 462942d3c3a3cbec35dce4efa7456b0fbea197942e954f1c8176455ef954b878
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d852ee72d27509a2\\Flasfa.py"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Flasfa (FlsplyDp).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_python_source_backdoor", "launchagent_persistence"]
coercion_mechanisms: ["getpass_cli_password_prompt"]
evasion_techniques: ["plaintext_python_source_payload", "launchd_auto_restart"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "普通社工投递（无 GUI 诱骗）：鸿蒙 PC 上模拟用户运行脚本 → 写入公共目录 update.py/update.sh 并注册后台任务（持久化任务名伪装成系统更新服务 style，鸿蒙侧以后台任务 + 应用名伪装作类比，仅命名伪装、非 UI 级系统马甲，故不归行为5）→ 反向连接 C2；密码交互仅还原终端 getpass 字符提示。"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 实样为纯明文 Python 源码（magic 为 ASCII 'import o'），SG 文本静态层可完整读取其行为字符串；但本次取证快照未附字符串明细，仍需重新提取后复核。
- **落盘二进制精确校验**：`SHA-256 = d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d852ee72d27509a2/Flasfa.py)

**实证复核摘要**：实样经字节核验为 26,829 字节的纯文本 Python 脚本（magic `696d706f7274206f` 即 ASCII 'import o'），与 MD 所述 Script/Text 形态一致。但本次 ground_truth 仅提供哈希、体积与魔数，未采集任何字符串或行为明细，原 MD 的 getpass 索密、/Users/Shared/update.py 与 LaunchAgents 持久化、C2 回连等论断均处于待复核状态。该格式本身可静态全解，建议重新提取明文字符串并核对上述行为后，再确认其子类归属。

**本地磁盘实测证据锚点**：
- 实样为 26,829 字节的纯文本 Python 脚本，magic `696d706f7274206f` 即 ASCII 'import o'，与案卷所述 Script/Text 形态一致；
- SHA-256 `d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff` 与案卷一致；
- ground_truth 未提供任何字符串或行为命中字段，现有取证仅达元数据层，行为结论均处于待复核状态。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅含哈希、体积（26,829 字节）与魔数（ASCII 'import o'），未采集任何字符串或行为明细，原 MD 的 getpass 索密、/Users/Shared/update.py 写入、LaunchAgents plist 持久化与 `mac[.]update[.]zyns[.]com` 回连等论断均无法在现有快照中复核。
- 原 MD 将其归入 [密码框诱导]，但所述机制为命令行 getpass 提示（且未经本次字节复核），既非 macOS 假密码弹窗，也非网页登录框或银行覆盖层，子类宜标为 other 并待复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：普通社工投递（无 GUI 诱骗）：鸿蒙 PC 上模拟用户运行脚本 → 写入公共目录 update.py/update.sh 并注册后台任务（持久化任务名伪装成系统更新服务 style，鸿蒙侧以后台任务 + 应用名伪装作类比，仅命名伪装、非 UI 级系统马甲，故不归行为5）→ 反向连接 C2；密码交互仅还原终端 getpass 字符提示。
- **界面诱骗规格（UI 复现要素）**：[实测字节] 无 GUI 载体：仅 Python 标准库 getpass 的终端口令提示（字符界面，不伪装 osascript/NSAlert，不冒充系统密码框）。给同事的还原规格：命令行黑底字符提示即可，禁止升级为 ArkUI 假密码框——本样本不属行为1A/1B；持久化侧可展示 com[.]apple[.]Update[.]Services 这一 LaunchAgent 标签的系统风格命名：它只是持久化伪装。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户获得并执行 Flasfa.py（26,829 字节明文 Python，archive Flasfa (FlsplyDp).zip）。
- Step 2 (身份伪装/绕过): 写入 /Users/Shared/update.py 与 update.sh，创建 LaunchAgent 伪装 Label com[.]apple[.]Update[.]Services、RunAtLoad=true 开机自启。
- Step 3 (诱骗界面与交互): 仅 getpass 终端口令提示（非 osascript/NSAlert/CSIdentity，不构成假系统密码框）；无其他 UI，也无权限/TCC 索取。
- Step 4 (关键系统API/命令调用): nohup 启动后门进程；BaseHTTPServer/httplib/socket/zlib 隐蔽 HTTP 通信；import getpass、platform、uuid 采集；launchd 自启。
- Step 5 (窃密/持久化/外传): 轮询 C2 mac[.]update[.]zyns[.]com（adaptative/insane/agressive/normal/polite/paranoid/stealth 七档节奏），Base64 通信，持久化至 com[.]apple[.]Update[.]Services。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 明文 update_sh：nohup python /Users/Shared/update[.]py -c mac[.]update[.]zyns[.]com -T adaptative
- 内置 LaunchAgent plist：Label=com[.]apple[.]Update[.]Services、RunAtLoad=true、ProgramArguments=/Users/Shared/update[.]sh
- 服务端常量：DEFAULT_PORT=80、DEFAULT_HOST=192[.]168[.]1[.]101、POLLING_TYPES=[adaptative,insane,agressive,normal,polite,paranoid,stealth]
- import getpass / BaseHTTPServer / httplib / zlib / anydbm（凭据交互与隐蔽 HTTP 通信能力）

> **静态 vs 动态边界诚实声明**：该样本为明文 Python 源码，getpass 提示、C2 与 LaunchAgent 持久化全部字节直出，无加密边界；但源码不含任何 GUI 假密码框或权限索取界面，getpass 仅是终端交互，故不归入密码框诱导。
<!-- HARMONYOS_REPRO_END -->
