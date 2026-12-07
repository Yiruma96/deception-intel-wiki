---
title: "[sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS挖矿窃权样本CoinMiner：ad-hoc签名冒用com.adobe.acc.installer欺骗安全审计）"
category: 高危权限诱导
platform: macOS
family: OSX.CoinMiner
sha256: fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c
archive_sha256: d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fabe0b41fb5bce6b\\com.adobe.acc.localhost"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CoinMiner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["adobe_reverse_dns_identifier_masquerade", "no_code_signing_certificate_observed"]
coercion_mechanisms: ["brand_trust_abuse"]
evasion_techniques: ["adobe_brand_name_masquerade", "no_certificate_chain_observed"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "侧载伪装正版套件安装器（仿冒 Adobe Creative Cloud 诱导用户手动放行未知来源侧载程序并在后台常驻）"
---
# [sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS挖矿窃权样本CoinMiner：ad-hoc签名冒用com.adobe.acc.installer欺骗安全审计）

> **一句话画像**：Trend Micro 披露的 1.08 MB macOS 恶意挖矿样本 `CoinMiner`：采用临时（ad-hoc）签名却把 `codesign_id` 伪造为 Adobe Creative Cloud 官方安装器标识 **`com.adobe.acc.installer`**，误导管理员与粗糙白名单工具将其当成正规 Adobe 组件放行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c` |
| 归档包 SHA-256 | `d3822e317c383afde363394eaf98527cb520985903713f5ac705a9197495e3da` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.CoinMiner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `CoinMiner/com.adobe.acc.localhost` / `1,083,052` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=com.adobe.acc.installer`) |
| 本地解包实体路径 | [com.adobe.acc.localhost](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fabe0b41fb5bce6b/com.adobe.acc.localhost) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fabe0b41fb5bce6b\com.adobe.acc.localhost`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [CoinMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CoinMiner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinMiner.zip`) |
| 挂载主事件档案 | [[[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案]] |

## 2. 实际攻击手法与静态逆向实证

- **临时签名冒用大厂 Bundle ID 实证**：无 Adobe 证书链却声明 `com.adobe.acc.installer`，属于 `SG` 签名真伪规则可零误报拦截的典型模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_adobe_creative_cloud_installer`
  - 诱导/胁迫机制：`fake_adobe_creative_cloud_updater_lure`
  - 规避与对抗特征：`adhoc_forged_com_adobe_acc_installer_id, open_source_miner_repackaging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅提取到 Mach-O 文件头 magic、体积与哈希，bin_certs 与 bin_beh 均为空数组，无任何可验证的签名标识、Bundle ID 或行为字符串，因此不能把 SG 静态文本层计入可解层。
- **落盘二进制精确校验**：`SHA-256 = fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fabe0b41fb5bce6b/com.adobe.acc.localhost)

**实证复核摘要**：本地实测确认该样本为 1,083,052 字节的 x86_64 Mach-O 二进制，哈希与文件名 `com.adobe.acc.localhost` 均与落盘记录一致，仅文件名层面可证其对 Adobe 反域名标识的模仿。然而 ground_truth 未提供任何签名元数据与行为字符串，原报告关于 ad-hoc 签名标识伪造及挖矿行为的核心论断均无本地字节佐证，属不可验证推断。受静态不透明边界限制，本样本诚实可解层应收缩为 HSDR 与 3B-Agent，SG 层不应计入。

**本地磁盘实测证据锚点**：
- 本地落盘文件 `com.adobe.acc.localhost` 实际体积为 1,083,052 字节，SHA-256 为 `fabe0b41fb5bce6bda8812197ffd74571fc9e8a5a51767bcceef37458e809c5c`，与 MD 主载荷哈希一致。
- 文件头 magic 为 `cffaedfe07000001`，即 64 位 Mach-O 且 cputype=0x01000007（x86_64），证实 MD 的 `Mach-O x86_64` 形态判断。
- ground_truth 中 `bin_certs` 与 `bin_beh` 均为空数组，未提取到任何内嵌签名证书或行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言该样本采用 ad-hoc 签名并把 codesign 标识伪造为 com.adobe.acc.installer，但 ground_truth 的 bin_certs 为空、且无任何 codesign 标识元数据，该关键论断无法在本地实测中验证。
- 原 MD 将其定性为挖矿木马 CoinMiner 并引用 Trend Micro 披露，但 ground_truth 的 bin_beh 为空，未提取到矿池域名、矿工算法字符串等行为证据，挖矿行为属未验证推断。
- 原 MD 在 solvable_layers 中标注 SG，但样本为无行为字符串的 Mach-O，SG 层缺少可验证静态文本，属于越界标注。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：侧载伪装正版套件安装器（仿冒 Adobe Creative Cloud 诱导用户手动放行未知来源侧载程序并在后台常驻）
- **界面诱骗规格（UI 复现要素）**：[同族/page-tagger OS-020 档案参考] 仿冒 Adobe Creative Cloud / 破解工具包诱导用户绕过 Gatekeeper 手动放行未签名二进制；本地磁盘实样 `1,083,052` 字节未签名 x86_64 Mach-O 内无明文弹窗文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与伪装): 借助伪装 Adobe/商业软件破解包投递未签名 x86_64 Mach-O（1.08 MB），诱导用户手工右键打开或允许运行未知来源应用。
- Step 2 (无签名逃逸): 二进制 `code_sig.signed = false`，不携带任何 Developer ID 签名，完全依赖用户交互放行。
- Step 3 (硬件侦察与动态加载): 符号表实测调用 `_sysctl` / `_sysctlbyname` 探测 CPU 核数与硬件环境，并通过 `_dlopen` 与多线程互斥原语初始化后台工作线程。
- Step 4 (后台驻留与资源劫持): [同族参考 TrendMicro/OS-020] 释放并拉起开源挖矿/I2P 后台持久化任务，无前台主窗口。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 本地实测 1,083,052 字节未签名 x86_64 Mach-O（`ncmds=16`, `sym_count=579`, `code_sig.signed=false`）。
- Mach-O `LC_SYMTAB` 实测导入 `_dlopen`、`_sysctl`、`_sysctlbyname` 与 `_pthread_mutexattr_*`；精确关联 `page-tagger OS-020` (`CoinMiner.zip`)。

> **静态 vs 动态边界诚实声明**：本地字节与符号表直接证实其为未签名 x86_64 Mach-O 并含硬件侦察/动态加载符号，但无明文 UI 文案或配置字符串（诚实剔除 SG 静态层）；假 Adobe 安装诱饵上下文参考同族 `OS-020` 与 TrendMicro 公开报告。
<!-- HARMONYOS_REPRO_END -->
