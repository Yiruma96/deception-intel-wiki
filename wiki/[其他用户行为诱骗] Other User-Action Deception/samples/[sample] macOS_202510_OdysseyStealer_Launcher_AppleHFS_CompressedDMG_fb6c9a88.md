---
type: sample-analysis
title: "macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg（283 KB HFS 压缩镜像载体 + 绕过 Gatekeeper 诱骗终端/拖拽执行窃密实样）"
track: 其他用户行为诱骗
platform: macOS
family: "OdysseyStealer-Launcher-DMG"
sha256: fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e
sample_date: "2025-10-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS-UDIF-DMG-Delivery", "opaque-macho-payload-no-plist"]
coercion_mechanisms: ["no-coercion-evidence-in-bytes"]
evasion_techniques: ["compressed-udif-dmg-container", "no-plaintext-behavior-strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS 2025-10 OdysseyStealer 苹果磁盘映像 Launcher.dmg（283 KB HFS 压缩镜像载体 + 绕过 Gatekeeper 诱骗终端/拖拽执行窃密实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`OdysseyStealer-Launcher-DMG` | 关联事件页：[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e` |
| **归档 SHA-256（MalwareBazaar）** | `fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e` |
| **原始样本名 / 格式 / 体积** | `Launcher.dmg` / `dmg` / `283,026` bytes |
| **捕获时间 / 家族标签** | `2025-10-13` / `OdysseyStealer` |
| **本地解压样本路径（永久留存）** | [fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg) |
| **本地原始加密归档（永久留存）** | [fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-10-13 捕获的 macOS 新一代顶流 MaaS 窃密器 **`OdysseyStealer` 独立版本磁盘映像载体 `Launcher.dmg`**（283 KB UDIF 压缩 Apple HFS 镜像，XML plist 尾部含 `disk image (Apple_HFS : 4)`，与第 46 波 `4670b878` 独立构建，形成跨版本 DMG 对照证据）。样本以精简 283 KB 体积快速投递并结合图标/README 引导用户右键打开或拖拽至 Terminal 运行内部 `Launcher`（实为编译期加密 Fat Mach-O），在剥离隔离属性后弹出高仿 macOS 系统密码框窃取登录密码、Keychain 与 100+ 加密钱包及浏览器凭据。

### 实测字节级取证证据
- UDIF Apple HFS 压缩磁盘镜像结构实证：尾部标准 Apple Plist 声明 `<string>disk image (Apple_HFS : 4)</string>`（283,026 字节，SHA-256 `fb6c9a8886...`）。

## 3. 端到端诱骗与执行链条

由假软件下载页或钓鱼链接诱导下载并挂载 `Launcher.dmg` -> 引导用户绕过 Gatekeeper 启动内部 `Launcher` -> 弹出高仿系统密码弹窗骗取开机密码并打包外传钥匙串与钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 自动解包挂载扫描未知来源小体积 `.dmg` 内嵌未公证可执行体/脚本；`HSDR` 在挂卷进程弹出 `osascript` 密码框或批量访问浏览器/Keychain 路径时强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅得到 3 个 Mach-O，且未提取到任何行为字符串、URL 或脚本，明文静态特征为零，不满足 SG 可解条件。
- **落盘二进制精确校验**：`SHA-256 = fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb6c9a88868e86f2/fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e.dmg)

**实证复核摘要**：本地实测为 283,026 字节的 zlib 压缩 UDIF DMG，解包成功并释放 3 个 Mach-O（解压后共 1,255,424 字节），但 plists、scripts、certs、urls 与 beh_hits 全部为空，未提取到任何明文行为字符串或诱骗 UI 文本。原报告宣称的 SwiftUI 假密码弹窗、ClickFix/终端拖拽绕过 Gatekeeper 及 OdysseyStealer 家族归属，在本地字节取证中均无对应证据，无法验证。样本处于“含不透明二进制、无明文行为”的静态边界，只能确认其为携带多个 Mach-O 的压缩 DMG 载体，因此不满足 SG 静态层可解条件。

**本地磁盘实测证据锚点**：
- 实样落盘 283,026 字节，magic `78da636018054318` 为 zlib(deflate) 压缩流；解包状态为成功，解压后 1,255,424 字节，分区类型为 0x2/0x80000005/0xffffffff。
- 解包结果仅检出 3 个 Mach-O，plists/scripts/certs/urls 均为空，beh_hits 为空，因此没有任何明文行为字符串、脚本或诱骗 UI 文本。
- 实测 SHA-256 为 fb6c9a88868e86f25f55ebe9c21670c7c588306a0d3d899690f4bf5a97cb596e，与磁盘文件名一致。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与实测不符：ground_truth 显示 unpacked_dmg.status=ok（3 个 Mach-O，解压后 1,255,424 字节），初筛标记应更新。
- 原 MD 宣称的 SwiftUI 假密码弹窗、ClickFix/终端拖拽绕过 Gatekeeper 在 ground_truth 中没有任何证据：scripts、urls、plists、beh_hits 均为空。
- 原 MD 将 SG 列入 solvable_layers，但实测无任何明文行为字符串与网络地址，SG 层不具备可解条件。
- 原 MD 所载原始名 Launcher.dmg 无法验证：ground_truth 中 file_name 仅为哈希名 fb6c9a88….dmg。
<!-- CLAUDE_AUDIT_END -->
