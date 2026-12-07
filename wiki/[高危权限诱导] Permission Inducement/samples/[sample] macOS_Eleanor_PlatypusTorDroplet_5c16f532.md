---
title: "[sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532（Backdoor.MAC.Eleanor：Platypus封装EasyDoc拖拽转换器静默部署Tor洋葱远控与WebShell）"
category: 高危权限诱导
platform: macOS
family: OSX.Eleanor
sha256: 5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad
archive_sha256: 6fe666ed0420e548a8ad177ca3df40fe1d5f7ddd4dfdbd1b99423d7d32c250c7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5c16f53276cc4ef2\\conn"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Eleanor.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_macos_macho_payload", "no_code_signature"]
coercion_mechanisms: ["unverified_trojanized_utility_lure"]
evasion_techniques: ["unsigned_binary", "empty_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4 CONTROL_DEVICE级联：仿合法文档工具的侧载应用运行后，以『安装/更新组件』名义请求系统级授权（等效管理员确认 + CONTROL_DEVICE 级持久化），安装系统级后台代理服务与隐藏信道，完成后级联驻留、用户难以撤销。"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 4,162,888 字节 Mach-O 的 bin_certs 与 bin_beh 均为空，无任何签名或明文行为字符串，SG 静态层不可达，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c16f53276cc4ef2/conn)

**实证复核摘要**：落盘 4,162,888 字节 x86_64 Mach-O，未提取到任何签名证书，bin_beh 为空，说明本次静态提取未获得任何明文行为字符串或 URL。原 MD 所述 Platypus-4.9 封装、DropSuffixes、隐藏 .dropbox 目录、Pastebin 回传、Bundle ID 与全部高敏行为命中，均无法在 ground_truth 中得到字节层面复核，属超出实证边界的描述。故该样本只能按不透明二进制处理，SG 静态层不成立，仅保留 HSDR 与 3B-Agent 的元数据与行为边界分析。

**本地磁盘实测证据锚点**：
- 落盘 4,162,888 字节 Mach-O（magic cffaedfe07000001），SHA-256 5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad 与主载荷一致。
- bin_certs 为空数组，未提取到任何代码签名证书。
- bin_beh 为空数组，未提取到任何明文行为字符串或 URL，静态可解信息仅限文件头与体积。

**自查纠偏记录（较旧版报告修正项）**：
- MD 中的 Platypus-4.9、DropSuffixes、.dropbox/sync/hs/hostname、Pastebin 回传与 Bundle ID 等，在 ground_truth 中均无对应字节证据。
- bin_beh 与 bin_certs 均为空，4.16 MB Mach-O 无任何可提取明文行为字符串，MD 的深度行为画像超出本次静态实证边界。
- MD 将 SG 纳入 solvable_layers 缺乏依据，应改标为不透明二进制并仅保留 HSDR/3B-Agent。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4 CONTROL_DEVICE级联：仿合法文档工具的侧载应用运行后，以『安装/更新组件』名义请求系统级授权（等效管理员确认 + CONTROL_DEVICE 级持久化），安装系统级后台代理服务与隐藏信道，完成后级联驻留、用户难以撤销。
- **界面诱骗规格（UI 复现要素）**：【静态边界】本 Mach-O 无 ObjC 类/方法，无明文 UI 字符串，弹窗与界面均非字节直出。【同族参考·Bitdefender OSX.Eleanor 分析】载体为 Platypus 生成的 droplet 文档转换器『EasyDoc Converter』：启动呈正常转换工具窗口/进度反馈，用户拖入文档即触发后台安装；pt_dossier 记录 PWD_DIALOG 信号（archive_name_match），对应 Platypus『以管理员身份运行』的授权密码框——即系统级提权确认。复现按『正常转换器界面 + 伪装授权弹窗』双层构造并标注同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 木马化『EasyDoc Converter』应用（Platypus droplet 封装）经下载站/论坛分发，诱饵为文档转换工具。
- Step 2 (身份伪装/绕过): Mach-O 完全未签名（signed=false，certs=[]），以合法工具外观与 Platypus droplet 结构混入；pt_dossier 命中 PWD_DIALOG（管理员授权弹窗信号）。
- Step 3 (诱骗界面与交互): 【同族参考】droplet 显示正常转换界面/进度反馈作掩护；经 Platypus 管理员授权密码框获取系统级权限。
- Step 4 (关键系统API/命令调用): 静态实证 _execve（拉起 Tor/脚本子进程）、_dlopen（动态加载组件）、_ptrace 与 _sysctl（反调试/环境侦察）；【同族参考】部署 Tor SOCKS 代理与隐藏服务、安装 conn 后门。
- Step 5 (窃密/持久化/外传): 【同族参考】conn 后门开启 WebShell 远程控制面，Tor 隐藏服务维持信道并持久化驻留、防撤权；C2 地址未出现在静态 URL 表中（静态仅见 Tor 官方文档链接）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- api_symbols: _execve、_dlopen、_ptrace、_sysctl（进程执行/动态加载/反调试侦察链）
- urls 含 hxxps://www[.]torproject[.]org/、hxxps://trac[.]torproject[.]org/8742 等 Tor 官方文档链接——内嵌 Tor 组件的静态铁证
- code_sig.signed=false、certs=[]；pt_dossier(OS-039, archive_name_match): detected_static_signals=[PWD_DIALOG]、mapped_behaviors=行为1A+行为4

> **静态 vs 动态边界诚实声明**：Tor 相关 URL、_execve/_dlopen/_ptrace 导入与未签名状态为字节级实证；假转换器界面、Platypus 授权密码框与 conn WebShell 链因 droplet 无明文 UI 字符串，以 [同族参考] Bitdefender 家族分析补齐（pt_dossier 同时命中行为1A 与行为4，PWD_DIALOG 信号已如实记录，若复现需双轨呈现）。
<!-- HARMONYOS_REPRO_END -->
