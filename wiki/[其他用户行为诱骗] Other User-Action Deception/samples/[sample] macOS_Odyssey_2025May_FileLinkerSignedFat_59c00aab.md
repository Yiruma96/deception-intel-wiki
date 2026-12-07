---
title: "[sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad
archive_sha256: e9a0159673452d279cd1ebf5e949e7a3227746e414a0b5992e1bd6539706cd3b
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\59c00aab2126eed4\\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["universal_fat_macho_binary", "opaque_stealer_payload"]
coercion_mechanisms: ["unverified_gatekeeper_social_lure"]
evasion_techniques: ["two_arch_universal_fat", "no_embedded_certificates", "no_readable_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）

> **一句话画像**：**2025-05-12** 在野落盘的 `Odyssey` macOS 窃密器实样 `File`（仅 168.9 KB，Universal Fat C++）：作为同族 MaaS 三巨头（`AMOS`/`Poseidon`/`Odyssey`）中体积最精悍的变体之一，采用无开发者证书的 `File-555549440243acaf445a3a6b86562a46fdcb1a4a` 临时签名并全量隐藏静态明文载荷，通常经假文档镜像或终端复制命令绕过 Gatekeeper 执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `File` / `2025-05-12` / `168,880` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `File-555549440243acaf445a3a6b86562a46fdcb1a4a` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\59c00aab2126eed4\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho`) |
| 本地加密归档包（密码 `infected`） | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **169 KB 极致瘦身双架构载荷**：同时打包 `x86_64` 与 `arm64` 两个完整切片却仅 168.9 KB，静态节区完全剥离明文 C2 域名与弹窗文案，证明纯静态字符串扫描面对 2025–2026 新一代 macOS 窃密器存在显著检出盲区。
- **与 Poseidon / AtomicStealer 形成纵向演进对照**：三者横跨 `2025-05`、`2026-07`、`2026-08` 三个时间节点，持续复现相同的 C++ Universal Fat + `-55554944` 临时签名范式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`generic_file_executable_lure`
  - 规避与对抗特征：`minimal_169kb_stripped_cpp_universal_fat, linker_signed_file_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在非开发机终端对来源于下载/挂载镜像的无公证 `-55554944` 临时签名 Universal Fat 可执行文件发出高危拦截。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用系统密码框或批量外传用户凭据文件，形成对静态混淆的有效闭环。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh=[]、bin_certs=[]，Universal Fat Mach-O 无明文行为字符串或 UI 文案，SG 无法提取诱骗特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho)

**实证复核摘要**：实样为 168,880 字节、FAT_MAGIC（ca fe ba be）且 nfat_arch=2 的双架构 Universal Fat Mach-O，bin_certs 与 bin_beh 均为空，未发现任何明文行为字符串、URL 或证书链。原报告的 File-55554944 临时签名、凭据与钥匙串窃取及 Gatekeeper 绕过均无法由 ground_truth 复核，静态可观测面止于文件级元数据。因此剔除 SG 层，按无已验证 UI 诱骗的静默窃密子轨保留，等待动态证据补充。

**本地磁盘实测证据锚点**：
- 实样落盘 168,880 字节，actual_sha256 与文件名一致（59c00aab…3fd3ad）。
- magic ca fe ba be 00 00 00 02：FAT_MAGIC 且 nfat_arch=2，为双架构 Universal Fat Mach-O。
- bin_certs=[]、bin_beh=[]：未发现内嵌证书链或任何行为字符串命中。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD给出 File-55554944… 临时签名 ID，但 ground_truth 的 bin_certs=[] 且无签名元数据，具体签名无法核实。
- 原MD宣称凭据与钥匙串窃取及 Gatekeeper 社会工程绕过，bin_beh=[] 无任何明文行为字符串，行为与诱骗链均未获字节级验证。
- 原MD称“全量隐藏静态明文载荷”并命中 stripped_or_encoded_binary，但 ground_truth 仅有空 bin_beh，无法区分“加密或剥离”与“无行为”。
- 原MD的家族 Odyssey 与首次捕获 2025-05-12 等元数据不在 ground_truth 中，无法由本地字节复核。
<!-- CLAUDE_AUDIT_END -->
