---
title: "[sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）"
category: APT攻击
platform: macOS
family: SysJoker
sha256: 1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac
archive_sha256: 34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1a9a5c797777f374\\inner_extracted\\1a9a5c79_types-config.ts"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\SysJoker.zip"
attack_surface: ["macos_apt_implant", "macos_developer_supply_chain_lure"]
coercion_mechanisms: ["typescript_config_file_masquerade"]
evasion_techniques: ["source_extension_binary_camouflage", "google_drive_dead_drop_c2", "launchagent_plist_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, SysJoker]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载包名冒充系统组件延迟突袭：伪装成 types-config.ts 的 Mach-O + LaunchAgent 冒充 com[.]apple[.]update 自启；dossier 另标注 黑2B·ohos.permission.ACCESS_USER_FULL_DISK（过权索取/绕过 Picker，推断级）"
---
# [sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）

> **一句话核心结论**：真实 Objective-See `SysJoker.zip` 实测样本（`types-config.ts` `1a9a5c797777`，98 KB），将双架构 Universal Fat Mach-O 伪装成 TypeScript 配置文件（Ad-Hoc 标识 `test-5555...`），经硬编码 Google Drive 下载链接动态解码真实 C2 并借助 LaunchAgents 持久潜伏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` |
| 归档包 SHA-256 / 体积 | `34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da` / `98,977` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **SysJoker** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门]] |
| 归档内核心路径 | `SysJoker/types-config.ts` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=test-555549448174817ef4cf398d975b7860466eaec7`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [SysJoker.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a9a5c797777f374/inner_extracted/1a9a5c79_types-config.ts) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a9a5c797777f374\inner_extracted\1a9a5c79_types-config.ts`) |

## 2. 实测逆向证据与攻击手法剖析

- **前端源码扩展名伪装可执行体**：二进制文件以 `.ts`（TypeScript 源码）命名却实为 Universal Fat Mach-O（Ad-Hoc 临时签名 `test-555549448174817ef4cf398d975b7860466eaec7`），链接 `libc++` 与 `libcurl.4.dylib`，极具开发者环境迷惑性。
- **Google Drive 死信箱动态寻址**：静态直接提取出硬编码死信箱地址 `hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`，通过合法云盘文档动态下发编码 C2 域名，并配合 `launchd_persist` 长期驻留。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 文件扩展名为 `.ts` 但文件头为 Mach-O Universal Fat + 硬编码 Google Drive 下载型死信箱 + LaunchAgents 驻留 | **直接命中** |
| `HSDR` | 拦截伪装源码文件被直接执行后访问 Google Drive 死信箱并写入持久化配置 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_developer_supply_chain_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`typescript_source_file_extension_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`ts_extension_macho_camouflage`, `universal_fat_adhoc_test_id`, `google_drive_dead_drop_c2`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载荷为无签名 Mach-O（bin_certs 为空）且存在 .ts 扩展名与 cafebabe magic 的强不一致，SG 可稳定判定其为伪装可执行体，故保留。
- **落盘二进制精确校验**：`SHA-256 = 1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a9a5c797777f374/inner_extracted/1a9a5c79_types-config.ts)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测内层 types-config.ts 为 360,176 字节 Universal Fat Mach-O（magic cafebabe），扩展名与真实格式强冲突，SHA-256 与 E1 修正后一致。载荷内嵌 Google Drive 下载分发链接，并命中 /Library/LaunchAgents 及其 com[.]apple[.]update[.]plist 伪装路径与 Safari 14_1_2 UA 字符串，可作为其 LaunchAgent 持久化与死信箱取件的实证。原报告 98 KB 体积口径与 libc++/libcurl 链接细节缺乏实测支撑，须按 360,176 字节更正。

**本地磁盘实测证据锚点**：
- 内层 1a9a5c79_types-config.ts 实测 360,176 字节，magic cafebabe00000002 证实为 Universal Fat Mach-O，而非 TypeScript 源码；SHA-256 1a9a5c79… 与 E1 修正值一致
- 载荷内嵌 hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu 作为动态载荷/C2 分发入口
- beh_hits 命中 /Library/LaunchAgents 与 /Library/LaunchAgents/com[.]apple[.]update[.]plist 伪装持久化路径，并内嵌 macOS 10_15_7 Safari 14_1_2 UA 字符串

**自查纠偏记录（较旧版报告修正项）**：
- 体积口径错误：原 MD 称 98 KB / 98,977 字节（含 3 项），而 ground_truth 实测该载荷文件为 360,176 字节
- 原 MD 称链接 libc++ 与 libcurl.4.dylib，ground_truth 的 bin_beh 与 top_payloads 中无对应依赖证据
- 原 MD 的 local_sample_path 仍指向 SysJoker.zip 归档而非 E1 修正后实测的内层 types-config.ts 文件路径
- archive_sha256 34928b11… 未被 ground_truth 覆盖核验；Ad-Hoc 标识 test-55554944… 亦无 certs 字段可逐字比对
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载包名冒充系统组件延迟突袭：伪装成 types-config.ts 的 Mach-O + LaunchAgent 冒充 com[.]apple[.]update 自启；dossier 另标注 黑2B·ohos.permission.ACCESS_USER_FULL_DISK（过权索取/绕过 Picker，推断级）
- **界面诱骗规格（UI 复现要素）**：无 GUI 诱骗界面。[实测字节] 载体伪装为 TypeScript 配置文件 types-config.ts（开发者视角像项目配置文件，诱导误双击/误执行）；持久化文件命名为 com[.]apple[.]update[.]plist 冒充 Apple 系统更新守护进程。无窗口、无标题、无按钮，纯文件命名伪装。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 恶意 Mach-O 伪装为 TypeScript 配置文件 types-config.ts，Universal Fat（x86_64/arm64），面向开发者供应链/代码仓库场景投放。
- Step 2 (身份伪装/绕过): Ad-hoc 签名（signing_id 为 test-555549448174817ef4cf398d975b7860466eaec7，无开发者证书）；释放 LaunchAgent 至 ~/Library/LaunchAgents/com[.]apple[.]update[.]plist 冒充苹果系统更新守护进程实现自启。
- Step 3 (诱骗界面与交互): 无任何弹窗/对话框——所有诱骗依赖文件扩展名与命名伪装。
- Step 4 (关键系统API/命令调用): 经 libcurl.4 的 _curl_easy_init/_setopt/_perform 从 hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu 下载下一阶段载荷；std::filesystem 系列符号创建/删除目录与文件；_popen/_system 执行 shell 命令。
- Step 5 (窃密/持久化/外传): LaunchAgent 开机自启持久化；Google Drive 死信箱同时充当 C2 与载荷分发通道。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 _curl_easy_init / _curl_easy_setopt / _curl_easy_perform（动态链接 libcurl.4，确证网络拉取通道）
- C++ filesystem 符号 __ZNSt3__14__fs10filesystem18__create_directoryERKNS1_4pathEPNS_10error_codeE 与 __ZNSt3__14__fs10filesystem8__removeERKNS1_4pathEPNS_10error_codeE（文件系统操作）
- 导入符号 _popen 与 _system（shell 命令执行能力）
- high_value_strings：Library/LaunchAgents/com[.]apple[.]update[.]plist（冒充 Apple 更新的 LaunchAgent 路径）及 signing_id=test-555549448174817ef4cf398d975b7860466eaec7（adhoc=true，无证书）

> **静态 vs 动态边界诚实声明**：导入符号、LaunchAgent 路径字符串、ad-hoc 签名与 Google Drive URL 均为静态字节直出；Google Drive 返回的加密载荷内容与后续协议未静态解密，行为链后段参考同族 SysJoker 公开分析。
<!-- HARMONYOS_REPRO_END -->
