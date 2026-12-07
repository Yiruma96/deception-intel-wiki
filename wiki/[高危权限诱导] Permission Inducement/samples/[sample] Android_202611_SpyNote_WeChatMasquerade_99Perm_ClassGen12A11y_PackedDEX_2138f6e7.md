---
type: sample-analysis
title: "Android 2026-11 SpyNote 仿冒微信包名 com.tencent.mm（99 项极限权限 + ClassGen12 无障碍服务 + 加密加壳零明文 DEX 实样）"
track: 高危权限诱导
platform: Android
family: "SpyNote-WeChat-PackedAPK"
sha256: 2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934
sample_date: "2026-11-19"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2138f6e7b1641392/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
attack_surface: ["android_accessibility_service_abuse", "wechat_package_name_impersonation"]
coercion_mechanisms: ["wechat_masquerade_accessibility_lure"]
evasion_techniques: ["maximalist_permission_manifest", "packed_encrypted_dex", "unsigned_stripped_certificate_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Android 2026-11 SpyNote 仿冒微信包名 com.tencent.mm（99 项极限权限 + ClassGen12 无障碍服务 + 加密加壳零明文 DEX 实样）

> 归属主线：`高危权限诱导` | 平台：`Android` | 家族：`SpyNote-WeChat-PackedAPK` | 关联事件页：[[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934` |
| **归档 SHA-256（MalwareBazaar）** | `2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934` |
| **原始样本名 / 格式 / 体积** | `0cde52a22676973616207325e6d28e43.apk` / `apk` / `3,056,478` bytes |
| **捕获时间 / 家族标签** | `2026-11-19` / `SpyNote` |
| **本地解压样本路径（永久留存）** | [2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2138f6e7b1641392/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk) |
| **本地原始加密归档（永久留存）** | [2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-19 实时捕获的 **`SpyNote` 仿冒微信官方包名 `com.tencent.mm` 的独立加壳变种**（3.05 MB，与第 44 波 `fb66eb76` 形成对比验证）。该样本将 `targetSdk` 刻意压低至 `28` 以豁免 Android 13+ 受限设置限制，在清单中暴力声明高达 **99 项权限**（覆盖 `ACCESS_BACKGROUND_LOCATION`、`ACCESS_SUPERUSER`、`ANSWER_PHONE_CALLS`、`ACCESS_NOTIFICATION_POLICY` 等），挂载随机化无障碍服务 **`genoms.filter.mega.ClassGen12`**；同时外层对 DEX 实施高强度加壳加密（静态 `dex_behavior_hits=0` 且无标准签名块），印证黑产正在结合“仿官方大厂包名 + 低 SDK 降级 + DEX 全壳化”对抗传统基于 DEX 明文特征的安卓杀软。

### 实测字节级取证证据
- 清单与组件铁证：`pkg=com.tencent.mm`、`sdk=16/28`、`perms=99`（含 `ACCESS_SUPERUSER`、`ACCESS_BACKGROUND_LOCATION`）、无障碍服务 `genoms.filter.mega.ClassGen12`，而 `dex_behavior_hits=0`、`certs=[]`。

## 3. 端到端诱骗与执行链条

以仿微信升级包/安装包诱骗侧载 -> 凭借 `targetSdk=28` 绕过新系统限制引导开启 `ClassGen12` 无障碍服务 -> 运行期内存解密 DEX 载荷全面接管短信、通话、定位与屏幕。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“顶级国民应用包名（`com.tencent.mm`）+ 签名与官方证书指纹不匹配 + 声明无障碍服务 + 99 项畸高权限”直接 100% 静态判黑；`HSDR` 在运行期阻断非官方签名包动态加载解密 DEX 并操作无障碍节点。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 报告自述加密加壳、零明文 DEX，本批 ground_truth 亦无代码证据，故诚实剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2138f6e7b1641392/2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk)

**实证复核摘要**：实样为 3,056,478 字节的 APK 容器，SHA-256 与报告完整匹配，确认样本真实落盘。报告宣称的 99 项权限、com.tencent.mm 仿冒包名、ClassGen12 无障碍服务与 stripped 证书链均未在本批 ground_truth 中获得字节级印证，且其自述加密加壳零明文 DEX 与保留 SG 相矛盾。故只能按静态元数据加行为边界的口径诚实降级，SG 层应予剔除。

**本地磁盘实测证据锚点**：
- 本地磁盘实存同名 APK：`2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.apk`，实测 3,056,478 字节，与报告体积一致。
- 实测 SHA-256 为 `2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934`，与文件名及 frontmatter 完全匹配。
- 文件头魔数 `50 4b 03 04` 证实为 APK 容器；无解包证据可核验其权限与代码声明。

**自查纠偏记录（较旧版报告修正项）**：
- E7-SG-OVERCLAIM：报告自述加密加壳零明文 DEX 仍保留 SG，与不透明代码状态矛盾。
- ground_truth 仅确认 3,056,478 字节 APK 与哈希，99 项权限、com.tencent.mm 包名、ClassGen12 无障碍服务、stripped 证书链均无解包证据。
- 报告未给出与「仿冒微信」相符的签名/包名字节交叉引用，品牌仿冒结论目前仅停留在叙述层。
<!-- CLAUDE_AUDIT_END -->
