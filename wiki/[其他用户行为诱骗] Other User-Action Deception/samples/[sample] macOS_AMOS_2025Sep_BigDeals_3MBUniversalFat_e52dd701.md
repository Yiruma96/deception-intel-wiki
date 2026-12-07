---
title: "[sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28MB膨胀双架构实样update：Ad-Hoc伪装电商促销名bigdeals+全量隐藏明文C++窃密）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350
archive_sha256: 20050fe2d1197b1df488a1381b5cd6f692f45acbe1087c092fb0ca8aca1638fb
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e52dd70113d1c6eb\\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["universal_fat_macho", "opaque_no_cleartext", "sizable_binary_footprint"]
coercion_mechanisms: ["unverified_promo_lure_camouflage"]
evasion_techniques: ["dual_arch_fat_binary", "no_extractable_cleartext"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28MB膨胀双架构实样update：Ad-Hoc伪装电商促销名bigdeals+全量隐藏明文C++窃密）

> **一句话画像**：**2025-09-05** 捕获的 **3.28 MB 膨胀型 `AmosStealer` Universal Fat C++ 实样** `update`（`adhoc=True`，内部代码签名 ID 伪装为电商/折扣风格词 **`bigdeals`**）：体量较同月常规 479 KB 变体膨胀近 7 倍且静态明文关键词彻底清零，凸显攻击者通过动态调整体积与签名 ID 对抗基于哈希与固定体积区间的静态查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `update` / `2025-09-05` / `3,278,568` 字节 |
| 形态 / 签名链 / CodeSign ID | `Universal Fat` / `Ad-Hoc 临时签名` / `bigdeals` |
| MalwareBazaar 情报标签 | `AmosStealer, InfoStealer, macho, macOS` |
| 本地解包实体路径 | [e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e52dd70113d1c6eb/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e52dd70113d1c6eb\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho`) |
| 本地加密归档包（密码 `infected`） | [e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **同一家族 7 倍体积跨度实证（479 KB -> 3.28 MB -> Wave 30 5.10 MB）**：实证 AMOS 商业后台支持按客户配置灵活填充体积与自定义 Ad-Hoc CodeSign ID（`setup` / `bigdeals` / `kext-tool-2.0.177`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_bloated_universal_fat_binary`
  - 诱导/胁迫机制：`fake_update_and_bigdeals_promo_camouflage`
  - 规避与对抗特征：`3_28mb_bloated_cpp_universal_fat, adhoc_codesign_bigdeals_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对外部下载无开发者公证、却以 `update` 等高风险更新词命名的 Ad-Hoc Universal Fat 载荷实施强阻断。
  - **HSDR（高敏行为识别）**：依靠运行时高敏行为链（假密码框 + 钥匙串/浏览器打包）免疫静态体积与名称变形。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_certs 与 bin_beh 均为空，二进制内无任何可解释的明文行为字符串，所以在体积膨胀且经过脱敏处理的 Mach-O 上，SG 静态语义层无法解出有效语义，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e52dd70113d1c6eb/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.macho)

**实证复核摘要**：本地实体确实存在，体积为 3,278,568 字节，且 SHA-256 与文件名一致；cafebabe/00000002 证实它是双架构 Universal Fat Mach-O，与报告中「双架构」的描述相符。但取证只提供文件头和体积，bin_certs 与 bin_beh 全为空；从静态分析层面看，既无法验证 AMOS 家族归属，也无法验证 Ad-Hoc CodeSign ID bigdeals、促销伪装以及明文清零等论断。按零信任口径，该样本只能保留 HSDR 与 3B-Agent 两个可解层，假密码弹窗与 C2 行为都属于未经证实的推断，不应写入证据链。

**本地磁盘实测证据锚点**：
- 本地实体存在且哈希自洽：e52dd701….macho，size=3,278,568 字节，actual_sha256 与文件名一致
- 魔数 cafebabe00000002 表明该文件是包含 2 个架构的 Universal Fat Mach-O
- bin_certs 与 bin_beh 均为空，没有抽取到证书链、明文行为或可疑字符串

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称 Ad-Hoc 签名的 CodeSign ID 为 bigdeals，但 ground_truth 的 bin_certs 为空，且没有签名解析字段，因此该标识符无法得到证实
- 「静态明文关键词彻底清零/全量隐藏」无法由空的 bin_beh 反证；空结果只代表本次抽取没有命中行为，不能证明二进制内不存在明文配置或 C2
- AMOS 家族归属、C++ 编译判断以及相对 479KB 基线近 7 倍膨胀等结论，都依赖本样本 ground_truth 之外的历史样本与外部情报，无法在本条核查中复核
- MalwareBazaar 情报标签与 2025-09-05 首次捕获时间属于外部来源声明，ground_truth 未提供对应字段
<!-- CLAUDE_AUDIT_END -->
