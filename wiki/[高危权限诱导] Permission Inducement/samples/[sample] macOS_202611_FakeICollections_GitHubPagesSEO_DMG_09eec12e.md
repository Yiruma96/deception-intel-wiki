---
type: sample-analysis
title: "macOS 2026-11 滥用 GitHub Pages 托管的仿冒桌面整理软件 iCollections_9.7.2.dmg（657 KB 伪版本号 DMG 钓鱼分发实样）"
track: 高危权限诱导
platform: macOS
family: "macOS-GitHubPages-FakeApp-DMG"
sha256: 09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee
sample_date: "2026-11-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/09eec12e7b01dd16/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
attack_surface: ["macOS-UDIF-DMG-Delivery", "masqueraded-utility-app-bundle", "debug-entitlements-present"]
coercion_mechanisms: ["utility-brand-masquerade-icollections"]
evasion_techniques: ["compressed-udif-dmg-container", "debug-test-entitlements", "no-plaintext-behavior-strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑Gatekeeper（鸿蒙 PC 侧载安装绕过）：经仿冒官网下载 DMG→挂载→拖拽安装仿冒品牌应用（com.utils.icollections/iCollections）→系统拦截→用户坚持打开完成侧载；对应鸿蒙上忽略「未知来源/未签名」警告安装仿冒应用的演示"
---
# macOS 2026-11 滥用 GitHub Pages 托管的仿冒桌面整理软件 iCollections_9.7.2.dmg（657 KB 伪版本号 DMG 钓鱼分发实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`macOS-GitHubPages-FakeApp-DMG` | 关联事件页：[[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` |
| **归档 SHA-256（MalwareBazaar）** | `09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` |
| **原始样本名 / 格式 / 体积** | `iCollections_9.7.2.dmg` / `dmg` / `657,767` bytes |
| **捕获时间 / 家族标签** | `2026-11-03` / `macOS-GitHubPages-FakeApp-DMG` |
| **本地解压样本路径（永久留存）** | [09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/09eec12e7b01dd16/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg) |
| **本地原始加密归档（永久留存）** | [09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-03 实时捕获的 **滥用 `github.io` 合法托管域名分发假 macOS 桌面效率工具的 `iCollections_9.7.2.dmg`**（657 KB 压缩 UDIF HFS 镜像，情报关联 `icollections-github-io`）。黑产批量注册高仿正版付费 Mac 工具的 GitHub Pages 站点（享受 `*.github.io` 极高域名信誉与免费 HTTPS），标注逼真版本号 `9.7.2` 吸引寻求免费破解版的 Mac 用户下载仅 657 KB 的超小 DMG（远小于正常正版桌面软件体积），落地窃密载荷骗取系统口令与钱包资产。

### 实测字节级取证证据
- GitHub Pages 分发超小假安装包实证：文件名 `iCollections_9.7.2.dmg`（仅 657,767 字节，标签 `dmg / icollections-github-io`），内含 HFS 分区映射 Plist。

## 3. 端到端诱骗与执行链条

搜索破解版 Mac 工具进入高仿 `icollections.github.io` 页面 -> 下载并挂载 657 KB 假 `iCollections_9.7.2.dmg` -> 引导绕过 Gatekeeper 运行窃密载荷并弹出假系统密码框。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, HSDR, 3B-Agent`
- **分层检出与防御落地**：`page-tagger` 标记在 `github.io` 等静态托管页提供付费 Mac 商业软件“免费 DMG 下载”高危钓鱼页；`SG` 与 `HSDR` 联合拦截未公证超小仿冒 DMG 启动后的窃密与弹框行为。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 提取物仅为 plist 与 entitlements 元数据，无行为字符串、URL 或脚本，SG 静态层不可解。
- **落盘二进制精确校验**：`SHA-256 = 09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/09eec12e7b01dd16/09eec12e7b01dd16bb04606e5f3c9e27bab9ac2af9c52878aac46d8f07ca8dee.dmg)

**实证复核摘要**：本地实测为 657,767 字节的 zlib 压缩 UDIF DMG，解包后 24,117,248 字节，含 3 个 Mach-O 与 `com.utils.icollections` 应用 bundle（最低系统 11.5），无脚本、证书或 URL 提取。字节中检出 `com.apple.security.get-task-allow`、temporary-exception 文件只读、`com.apple.testmanagerd` 等调试/例外 entitlements，结合 `com.utils.*` 通用前缀，符合重打包/仿冒应用的形式特征。GitHub Pages 分发与 Poseidon Stealer 归属在本地没有 URL、域名或行为字符串佐证；静态边界止于封装与 entitlements 事实，SG 层不可解。

**本地磁盘实测证据锚点**：
- 实样 657,767 字节，zlib 压缩 UDIF（magic `789cedda314e0241`），解包后 24,117,248 字节，含 3 个 Mach-O。
- plist 实测：CFBundleIdentifier `com.utils.icollections`、CFBundleName `iCollections`、CFBundleExecutable `iCollections`、LSMinimumSystemVersion 11.5。
- beh_hits 检出 `com[.]apple[.]security[.]get-task-allow`、`com[.]apple[.]security[.]temporary-exception[.]files[.]absolute-path[.]read-only`、`com[.]apple[.]testmanagerd` 等调试/例外 entitlements，且无 scripts/certs/urls 提取。

**自查纠偏记录（较旧版报告修正项）**：
- 初筛标记 E2-UNEXTRACTED-DMG 与实测矛盾：ground_truth 显示解包成功，解压后 24,117,248 字节、含 3 个 Mach-O。
- GitHub Pages 托管分发与 Poseidon Stealer 归属在 ground_truth 中没有任何 URL、域名或行为证据支撑。
- 原 MD 所称版本号 9.7.2 无法验证：plist 仅提取到 CFBundleIdentifier/Name/Executable 与 LSMinimumSystemVersion=11.5，无 CFBundleShortVersionString。
- page-tagger 不适用于 macOS 二进制样本（无网页 UI 文本）；SG 层也因为无明文行为串而不可解。
- 实测检出 get-task-allow、testmanagerd 等调试/例外 entitlements，原 MD 未记录这一关键签名线索。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑Gatekeeper（鸿蒙 PC 侧载安装绕过）：经仿冒官网下载 DMG→挂载→拖拽安装仿冒品牌应用（com.utils.icollections/iCollections）→系统拦截→用户坚持打开完成侧载；对应鸿蒙上忽略「未知来源/未签名」警告安装仿冒应用的演示
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 含背景图（has_bg_image=true）与单一 App 包，plist 伪装为 iCollections（bundle_id=com.utils.icollections、可执行名 iCollections、LSUIElement=false、usage_descs 空）；背景图内文字未 OCR，按 DMG 惯例推断为「拖拽到 Applications」安装引导 [场景推断]。[系统行为] 非商店仿冒应用首次启动会被 Gatekeeper 拦截，用户需右键「打开」或系统设置「仍要打开」放行，这是 macOS 系统侧 UI，非样本字节；落地页为 GitHub Pages 仿冒站（deep_gt 无域名明文，复现时域名需另行采集，不得编造）

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户经 GitHub Pages 仿冒站点下载 iCollections_9.7.2.dmg（伪版本号），DMG 解包正常（33,554,432 字节），挂载后含背景图与仿冒 App 包
- Step 2 (身份伪装/绕过): App 包冒充正版 iCollections（bundle_id=com.utils.icollections）；deep_gt 节选未含内层 code_sig，未见公证证据，按非商店仿冒应用链路首次运行将触发 Gatekeeper 拦截，用户经右键打开或「仍要打开」放行（绕过在系统侧，样本内无静态绕过指令）
- Step 3 (诱骗界面与交互): DMG 挂载窗口以背景图引导拖拽安装，应用名称/图标仿冒正版品牌；dmg.scripts=[]，无安装脚本、无假密码框
- Step 4 (关键系统API/命令调用): 内层 Mach-O 导入 std::__fs::filesystem 的 __copy_file/__remove_all/__create_directory/recursive_directory_iterator，运行后可执行文件复制、目录创建与清理
- Step 5 (窃密/持久化/外传): 静态无 URL、无网络与持久化明文字符串，安装后真实意图处于行为边界，需在沙箱或鸿蒙侧载复现中观察，不得编造

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG status=ok，decompressed_bytes=33,554,432，has_bg_image=true，dmg.scripts=[]
- dmg.plists 单条：bundle_id=com.utils.icollections、bundle_name=iCollections、executable=iCollections、LSUIElement=false、usage_descs={}
- 内层 Mach-O x86_64，ncmds=18，sym_count=281，导入 std::__fs::filesystem 的 __copy_file/__remove_all/__create_directory/recursive_directory_iterator

> **静态 vs 动态边界诚实声明**：DMG 容器、Info.plist、背景图标志与内层文件系统符号为字节直证；落地页文案、Gatekeeper 绕过提示与安装后外传行为不在 DMG 字节内（背景图文字未 OCR、无网络明文），归入 Gatekeeper 侧载绕过是基于「非商店渠道仿冒应用必经系统拦截」的链路推断，已标注 [系统行为/推断]。
<!-- HARMONYOS_REPRO_END -->
