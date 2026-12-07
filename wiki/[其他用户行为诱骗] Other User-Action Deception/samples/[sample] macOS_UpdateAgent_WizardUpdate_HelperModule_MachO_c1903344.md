---
title: "macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "UpdateAgent/WizardUpdate"
sha256: c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5
archive_sha256: "3ec6b832b8942b877d370b219489e95280923c1ce0dd1f0aa78e4d73ecad2f9f"
first_seen: "2021-10-22"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c19033444f29cb39\\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip"
attack_surface: ["zip_nested_macho_helper", "no_plaintext_behavior_strings"]
coercion_mechanisms: ["no_verifiable_coercion_artifact"]
evasion_techniques: ["nested_zip_binary_layer", "opaque_unstringed_macho"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **原始交付文件名 / 归档** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **归属家族 / 赛道** | `UpdateAgent/WizardUpdate` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-10-22`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `13,829` 字节 |
| **本地落盘路径（永久留存）** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5) |
| **本地归档路径** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 核心发现摘要

`UpdateAgent` / `WizardUpdate` 家族经典二阶段载荷 `HelperModule`（压缩 ZIP 13 KB，内含 90,768 字节 `x86_64` C++ Mach-O，魔数 `cffaedfe 07000001`）。该家族以假装常用软件更新器或系统助手切入 macOS，先绕过 Gatekeeper 落地驻留，再按云端指令升级投放高危广告劫持或窃密二阶段载荷。

## 3. 逆向与静态结构实证

- 二进制结构：`x86_64` 64 位 Mach-O（90,768 B），链接 `/usr/lib/libc++.1.dylib` 与 `/usr/lib/dyld`，含 `__gcc_except_tab` 与 `__unwind_info` 段，无 Apple Developer ID 商业签名。
- 名称伪装：仅以中性系统组件名 `HelperModule` 封装于归档内，落地至用户目录后与合法应用 Helper 高度混淆。
- 历史演进定位：`UpdateAgent` 是从早期 macOS 假 Flash/PDF 更新器向现代云端分阶段加载器演进的代表，后续被 AMOS/MacSync 进一步简化为无文件脚本链。

## 4. 完整诱导与攻击链还原

伪装软件更新包诱导用户允许运行 -> 释放嵌套 `HelperModule` 二进制并建立驻留 -> 采集主机硬件与浏览器指纹回传 -> 按需拉取下游广告劫持或窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-Updater-Dropper`, `macOS-Adware-To-Backdoor`
- **诱导心理机制**：`fake-system-helper-masquerade`, `bundled-software-installer-lure`
- **对抗逃逸特征**：`nested-zip-payload`, `unsigned-cpp-macho`, `staged-second-payload-fetch`
- **分层落地判定**：`SG` 识别无签名 `HelperModule` 类伪系统命名二进制；`HSDR` 监控非 `/Applications` 路径释放的 Mach-O 写入 `LaunchAgents` 或修改浏览器配置；`3B-Agent` 结合诱饵安装器来源与二阶段下载行为综合判黑。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — Mach-O 成员未提取到任何明文字符串、URL、证书或行为命中，静态 SG 层缺乏可判定的文本面，因此剔除 SG，仅保留 HSDR/3B-Agent 行为与动态边界层。
- **落盘二进制精确校验**：`SHA-256 = c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5)

**实证复核摘要**：本地实样共 13,829 字节，是仅含单个成员 HelperModule 的 ZIP 容器，该成员 90,768 字节、magic cffaedfe，系标准 64 位 Mach-O 可执行体。对该 Mach-O 的 urls/certs/beh_hits 均为空，未取得任何明文字符串、外联地址、证书或行为命中，属于静态不可透明层。原 MD 所述的假更新器界面、捆绑安装诱导与二次载荷拉取均无法在本地字节中复核，本次仅能确认『ZIP 内嵌、未提取到证书线索的 Mach-O 模块』这一形态事实，行为结论应待深度反汇编或动态沙箱补充。

**本地磁盘实测证据锚点**：
- 磁盘实样 c1903344… 共 13,829 字节，magic 504b030414000800 表明其为 ZIP 容器，且仅含 1 个成员 HelperModule。
- 成员 HelperModule 大小 90,768 字节，magic cffaedfe，为标准的 64 位 little-endian Mach-O 可执行体。
- 对该 Mach-O 的解包取证结果中 urls、certs、beh_hits 均为空数组、script_head 为空，本批次未提取到任何明文 IOC 或行为串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称的『假更新器投放、捆绑安装诱导、二次载荷拉取』及 UpdateAgent/WizardUpdate 家族归属，在 ground_truth 中无任何对应证据：该 Mach-O 的 urls、certs、beh_hits 全为空数组，script_head 为空。
- 原 MD 表格中『实测样本大小 13,829 字节』指的是外层 ZIP，标题却称 90.7KB 模块，体量与 SHA-256 的统计基准被混用（外层 c190… 与成员 939ceb… 未分开列出）。
- 原 MD 列出的 archive_sha256 3ec6b8… 在 ground_truth 中无对应字段，无法复核。
- 父事件 CVE-2021-30657 被描述为『无 Mach-O 的纯脚本应用捆绑包』，与本样本 ZIP 内嵌 Mach-O 的形态不符，父子挂靠存在错配风险。
<!-- CLAUDE_AUDIT_END -->
