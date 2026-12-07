---
title: "macOS 2026-04 MacSync 162KB 标准化无签名 DMG 模板实样（47a5467c）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "MacSync"
sha256: 47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82
first_seen: "2026-04-15"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\47a5467c35b34a28\\47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip"
attack_surface: ["macOS-unsigned-DMG-delivery", "unsigned-app-bundle"]
coercion_mechanisms: ["dmg-mount-and-open", "gatekeeper-trust-prompt"]
evasion_techniques: ["no-code-signing-certificates", "compact-162KB-dmg-template", "no-embedded-scripts-or-urls"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS 2026-04 MacSync 162KB 标准化无签名 DMG 模板实样（47a5467c）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82` |
| **原始交付文件名 / 归档** | `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg` |
| **归属家族 / 赛道** | `MacSync` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-04-15`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `165,927` 字节 |
| **本地落盘路径（永久留存）** | [47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/47a5467c35b34a28/47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg) |
| **本地归档路径** | [47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip) |
| **父级事件档案** | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 核心发现摘要

2026-04-15 实时捕获的 `MacSync` 162 KB 无签名 DMG（`47a5467c`），内部再次精准复现 `www.app` 极简占位结构。连同 2026-01 `Start.dmg`（48 KB）、2026-07 `Launcher.dmg`（115 KB）与 2026-09 `Wavel.dmg`，纵向实证 `MacSync` 在 2026 年四个季度均稳定保持 `<200 KB` 极简 `www.app` DMG 工业化投递模具。

## 3. 逆向与静态结构实证

- 跨季度工业化模具铁证：162 KB UDIF DMG 内嵌 `www.app` 占位启动器且零 Apple Developer ID 签名，与 1 月 `013c6bba`、7 月 `12f1e8ea` 共享完全相同的生成模板。
- 规避传统桌面应用体量特征：极小体量表明其仅承担视觉引导与二阶段 `osascript`/`curl` 触发壳职责。

## 4. 完整诱导与攻击链还原

经假工具官网或搜索广告下载 162 KB DMG -> 挂载卷内图文引导用户手动绕过 Gatekeeper 或拖入终端 -> 触发二阶段 `MacSync` 假密码框与 FDA 权限诱导。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-App-Bundle`
- **诱导心理机制**：`dmg-visual-gatekeeper-bypass-coaching`
- **对抗逃逸特征**：`standardized-162kb-www-app-dmg`, `unsigned-ad-hoc-bundle`
- **分层落地判定**：`SG` 锁定 `<250 KB` 无签名 DMG + `www.app` 模板特征；`HSDR` 与 `page-tagger` 在挂载执行阶段阻断由挂载卷派生的 `osascript`/`curl` 外联链；`3B-Agent` 串联全年度 `MacSync` 家族特征拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅获得 plist 元数据与 3 个 Mach-O 二进制，scripts/urls/certs 均为空且无明文行为字符串，SG 静态规则缺乏可命中的字节依据，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/47a5467c35b34a28/47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg)

**实证复核摘要**：本地实测为 165,927 字节的紧凑型 DMG，解包成功并释放 1,386,496 字节内容，内含 3 个 Mach-O 与名为 AppleLake 的无签名应用包（certs 为空）；除 plist 元数据与 Apple 官方 DTD 字符串外，未提取到脚本、URL 或明文行为字符串。因而无法静态验证原 MD 所称的 MacSync 家族归属、www.app 占位结构、图文诱导绕过 Gatekeeper 或骗取密码等行为，其家族与父级事件引用均缺乏字节支撑，且与 com[.]utils[.]AppleLake 元数据相矛盾。建议保留该样本作为无签名 DMG 投递模板的取证对象，但须按实测元数据重写证据链，并将 SG 静态层剔除。

**本地磁盘实测证据锚点**：
- 磁盘实测 DMG 为 165,927 字节，SHA-256 `47a5467c…ed82` 与文件名一致，解包 status=ok，解压后 1,386,496 字节。
- 解包 plist 仅含 CFBundleIdentifier `com[.]utils[.]AppleLake`、CFBundleName/Executable `AppleLake`、LSMinimumSystemVersion `10.15`，共 3 个 Mach-O。
- 解包 scripts=[]、certs=[]、urls=[]；beh_hits 仅为 plist DTD（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd）与 bundle id 字符串，无行为字符串与签名证书。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称内部“再次精准复现 www.app 极简占位结构”，实测可执行包为 AppleLake，未见 www.app 相关字节或名称证据。
- 原 MD 声称存在“图文引导放行并骗取密码”的诱导行为，但解包 scripts=[]、urls=[]、beh_hits 仅含 plist DTD 与 bundle id，无脚本、UI 文本或网络端点可支撑该结论。
- 原 MD 将 SG 列入 solvable_layers，但 Mach-O 无明文行为字符串，静态规则缺少命中字节；自动初筛 E2-UNEXTRACTED-DMG 亦与 ground_truth 解包成功状态不符。
<!-- CLAUDE_AUDIT_END -->
