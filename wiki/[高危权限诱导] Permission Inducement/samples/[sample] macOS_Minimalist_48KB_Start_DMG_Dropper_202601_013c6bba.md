---
title: "macOS Start.dmg（2026-01 极限压缩 48KB 无签名微型 DMG 加载器实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "macOS-DMG-Dropper"
sha256: 013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9
archive_sha256: "93d66f835da2e8dbd755fcdd439361194bb14556a7d938dc5804b65906921206"
first_seen: "2026-01-16"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\013c6bba039935c1\\Start.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip"
attack_surface: ["macOS DMG container", "unsigned installer bundle", "Gatekeeper trust bypass"]
coercion_mechanisms: ["generic installer trust naming", "manual Gatekeeper override"]
evasion_techniques: ["ultra-minimal 48KB container", "unsigned no-certificate bundle", "no embedded URLs or scripts"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5：鸿蒙 PC 侧载应用包名冒充系统安装器（bundle_id com.utils.installer，应用名 installer）→ 延迟一段时间后启动突袭执行命令；投递层叠加 Gatekeeper 绕过（右键打开无签名 DMG）"
---
# macOS Start.dmg（2026-01 极限压缩 48KB 无签名微型 DMG 加载器实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9` |
| **原始交付文件名 / 归档** | `Start.dmg` |
| **归属家族 / 赛道** | `macOS-DMG-Dropper` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-01-16`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `49,172` 字节 |
| **本地落盘路径（永久留存）** | [Start.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/013c6bba039935c1/Start.dmg) |
| **本地归档路径** | [013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip) |
| **父级事件档案** | [[[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案]] |

## 2. 核心发现摘要

2026-01-16 捕获的极限微型 macOS 镜像 `Start.dmg`（仅 48 KB），与正常商用 macOS 应用动辄数十 MB 的体量形成尖锐反差，内部仅封装极小 `www.app` 外壳，典型用于 SEO 投毒与 ClickFix 后置引导用户在忽略 Gatekeeper 告警后拉取在线二阶段窃密体。

## 3. 逆向与静态结构实证

- 极限体量异常：完整 GPT/UDIF 磁盘镜像仅 49 KB（`magic=78016360` zlib 压缩流），显著低于常规 GUI 应用包体量下限。
- 结构特征：分区表含 Protective MBR 与 Primary GPT Header，卷内检出占位 `www.app` 引用，未包含任何有效 Apple Developer ID 签名。
- 与 Wave 37 `12f1e8ea`（`MacSync Launcher.dmg`，同为 `78016360` + `www.app` 模具）高度同源，证明地下 DMG 打包器在 2026 上半年呈现工业化模板复用。

## 4. 完整诱导与攻击链还原

搜索广告或社工下载 `Start.dmg` -> 挂载卷内视觉指引诱导用户绕过 Gatekeeper 手动允许运行 -> 微型脚本外壳落地或无文件拉取真正远控/窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-Dropper`
- **诱导心理机制**：`generic-start-installer-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`ultra-minimal-48kb-dmg`, `zlib-level1-stream`, `unsigned-dropper`
- **分层落地判定**：`SG` 针对 `<150 KB` 无签名 DMG + `www.app` 模板特征赋予高先验风险；`HSDR` 阻断自挂载镜像启动且无公证票据的进程外联拉取脚本；`page-tagger` 捕获挂载窗口指引与系统安全弹窗；`3B-Agent` 综合体量异常、签名缺失与下载来源实施强拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包，plist 与 3 个 Mach-O 的容器级元数据可静态观测，故保留 SG；但 Mach-O 内部行为字符串未在 ground_truth 中体现，SG 结论仅能到容器与元数据层。
- **落盘二进制精确校验**：`SHA-256 = 013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/013c6bba039935c1/Start.dmg)

**实证复核摘要**：本地实测确认 `Start.dmg` 为 49,172 字节、SHA-256 一致的 DMG，解包成功并释放约 1.28 MB 内容，内含 3 个 Mach-O 与一个标识为 `com.utils.installer` 的 installer 包，certs 为空提示未见代码签名。解包结果中 urls 与 scripts 均为空，唯一行为命中是 plist 的 Apple 官方 DTD 声明，因此原报告所称 www.app 外壳与 SEO/ClickFix 在线二阶段窃密链在当前字节证据中无法成立。该样本可诚实定级为无签名、极简体积的可疑 macOS 安装器/投递载体；静态层可覆盖容器与元数据，但 Mach-O 内部行为及真实投递目标仍属不可见边界，需补充二进制级验证后方可升级结论。

**本地磁盘实测证据锚点**：
- DMG 解包成功，解压后 1,284,096 字节，含 3 个 Mach-O；plist 记录 CFBundleIdentifier `com.utils.installer`、CFBundleExecutable `installer`、LSMinimumSystemVersion `10.15`，certs 为空。
- 解包结果 urls 与 scripts 均为空，唯一 beh_hits 为 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`，系 plist 标准声明，不构成外联或二阶段证据。
- 落盘 `Start.dmg` 实测 49,172 字节，SHA-256 `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9` 与报告一致，归档路径可核验。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称内部封装极小 www.app 外壳，实测 plist 为 CFBundleIdentifier `com.utils.installer`、CFBundleExecutable `installer`，无任何 www.app 证据。
- 原 MD 所述 SEO 投毒与 ClickFix 后置引导、拉取在线二阶段窃密体，在实测 urls=[]、scripts=[]、beh_hits 仅含 Apple DTD 的情况下完全无字节支撑。
- 自动化初筛 E2-UNEXTRACTED-DMG 与实测 DMG 已成功解包（status ok）相矛盾；E8 标记缺失 parent 字段，但 MD frontmatter 实际已存在 parent_event，两项初筛标记均需复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5：鸿蒙 PC 侧载应用包名冒充系统安装器（bundle_id com.utils.installer，应用名 installer）→ 延迟一段时间后启动突袭执行命令；投递层叠加 Gatekeeper 绕过（右键打开无签名 DMG）
- **界面诱骗规格（UI 复现要素）**：[实测] DMG 含背景图（has_bg_image=true）；Info.plist 中 bundle_name=installer、executable=installer、bundle_id=com.utils.installer，整体冒充通用系统安装器身份；LSUIElement=false（未在 plist 中声明后台隐身）；[同族参考] 双击后展示仿系统「安装器」进度窗或静默等待，随后经 _system 执行 shell 命令

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 仅 48KB 的极限压缩微型 DMG（Start.dmg）投递，用超小体积规避基于体积或富特征的筛选
- Step 2 (身份伪装/绕过): 挂载后以背景图引导双击，bundle 命名为「installer」，并伪造 com.utils.installer 身份冒充系统安装组件；adhoc 签名且无证书，需右键打开绕过 Gatekeeper
- Step 3 (诱骗界面与交互): 用户以为在运行普通安装器，实际只触发一个极简 Foundation 程序（仅 14–15 个符号）；该程序可延迟数分钟再行动以规避沙箱与人工观察（[同族参考] M6_SYS_MASQUERADE_DELAY）
- Step 4 (关键系统API/命令调用): 唯一导入 API 为 _system，经 Foundation 与 libobjc 调用 shell 执行内联命令（命令内容静态不可见）
- Step 5 (窃密/持久化/外传): 由 _system 拉取并执行第二阶段载荷或写入持久化，具体 URL 与命令无静态证据（档案归为 M1_DMG_GATEKEEPER_LURE 与 M6_SYS_MASQUERADE_DELAY 组合）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Info.plist: bundle_id=com.utils.installer, bundle_name=installer, executable=installer, LSUIElement=false, usage_descs 为空
- 内层 Mach-O（x86_64 与 arm64）code_sig.signed=true 但仅 adhoc，signing_id=com.utils.installer，certs 与 entitlements 全空
- api_symbols=["_system"]，sym_count=14~15，frameworks=[Foundation, libobjc.A]（功能极简、唯一执行面为 shell）
- pt_dossier exact_sha256：catalog_id=MB-c064，original_file_name=Start.dmg，attack_patterns=M1_DMG_GATEKEEPER_LURE; M6_SYS_MASQUERADE_DELAY，mapped_behaviors=行为5·系统马甲/隐身延迟

> **静态 vs 动态边界诚实声明**：本地字节直接证实了三件事：plist 身份冒充 installer、adhoc 签名，以及唯一导入 API _system；但 LSUIElement=false 说明「后台隐身」并非来自 plist 声明，而是档案 MASQ_HIDDEN 的归类与延迟执行判断；具体 shell 命令、二阶段 URL 与持久化点均无静态字符串支撑，标注为同族参考。
<!-- HARMONYOS_REPRO_END -->
