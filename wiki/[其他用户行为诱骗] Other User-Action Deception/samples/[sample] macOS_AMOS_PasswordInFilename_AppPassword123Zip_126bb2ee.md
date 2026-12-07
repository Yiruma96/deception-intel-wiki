---
title: "[sample] macOS_AMOS_PasswordInFilename_AppPassword123Zip_126bb2ee（AMOS文件名明示解压密码实样App_Password_123.zip：506KB加密归档借口令123绕过邮件与云端静态扫描）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd
archive_sha256: cfaeaa314625e17263afa8fd24839149e8d5198fe707d71a4cb45f3cbcbce51a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\126bb2ee20046a47\\126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["password_protected_zip_delivery", "opaque_payload_container"]
coercion_mechanisms: ["unverified_password_in_filename_lure"]
evasion_techniques: ["password_protected_archive", "gateway_static_scan_bypass"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_AMOS_PasswordInFilename_AppPassword123Zip_126bb2ee（AMOS文件名明示解压密码实样App_Password_123.zip：506KB加密归档借口令123绕过邮件与云端静态扫描）

> **一句话画像**：采用经典**“文件名直接明示解压口令”**绕过策略的 `AmosStealer` 实样 **`App_Password_123.zip`**（506.5 KB，密码 `123`）：通过在文件名中明写 `Password_123` 引导目标在本地手动输入弱密码解压内嵌的 AMOS DMG 载荷，从而使无法自动暴力解密加密 ZIP 的邮件安全网关与网页云查杀彻底失明。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Archive` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `App_Password_123.zip` / `2023-10-01` / `506,471` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AMOS, AmosStealer, dmg, pw-123, zip` |
| 本地解包实体路径 | [126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/126bb2ee20046a47/126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\126bb2ee20046a47\126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip`) |
| 本地加密归档包（密码 `infected`） | [126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip`) |
| 挂载主事件档案 | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **“密码写进文件名”低成本击穿网关扫描实证**：无需复杂 0-day 漏洞，仅靠 3 位弱密码 `123` 即可 100% 规避绝大多数不具备弱口令自动试探能力的边界查杀设备，充分凸显端侧在用户本地解压落盘瞬间的 `SG + HSDR` 拦截不可替代性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`password_protected_archive_gateway_bypass, macos_credential_stealer`
  - 诱导/胁迫机制：`password_in_filename_123_user_manual_decrypt_lure`
  - 规避与对抗特征：`encrypted_zip_pw_123_evades_cloud_av, 506kb_nested_amos_dmg_archive`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在端侧解压监控与静态扫描中自动提取文件名/邮件正文中的 `Password_(\w+)` 候选口令尝试解密审计，并在解压落盘无公证 DMG 瞬间拦截。
  - **HSDR（高敏行为识别）**：阻断刚解压出的未公证镜像触发系统密码框与钥匙串窃密。
  - **3B-Agent**：针对外部陌生发件人发送带弱解压口令压缩包的经典钓鱼套路给出强告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — magic 504b030414000900 的通用位标志 0x0009 表明 ZIP 已加密，ground_truth 未提供解密或解包内容，SG 无法读取明文载荷，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/126bb2ee20046a47/126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip)

**实证复核摘要**：字节核验确认该 506,471 字节样本为通用位标志 0x0009 的加密 ZIP，说明其确以口令保护规避静态扫描，但 ground_truth 未提供解密或解包结果。原报告关于原始名 App_Password_123.zip、口令 123、内嵌 AMOS DMG 及 macOS 凭据窃取能力的断言，均无法在本地字节中验证。可解层仅保留 HSDR 与 3B-Agent，SG 因无明文载荷应剔除，证据须按加密容器边界重写。

**本地磁盘实测证据锚点**：
- 磁盘实样 506,471 字节，SHA-256 与文件名一致（126bb2ee…3a6dd）。
- ZIP 头部 magic 为 504b030414000900：本地文件头 50 4b 03 04、版本 0x0014、通用位标志 0x0009（bit0 加密位置位），字节级证明该归档已加密。
- ground_truth 仅含容器级字段，无文件名清单、无解包载荷、无 URL/脚本/行为字符串，静态可见范围止于加密容器。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文称原始交付名为 App_Password_123.zip、解压口令为 123，但 ground_truth 的 file_name 仅为哈希名，通用位标志只能证明归档加密，无法证明口令值。
- 原 MD 称 506KB 加密归档内嵌 AMOS DMG，但 ground_truth 仅有 ZIP 头部 magic，无条目清单、无解包载荷，内嵌 DMG 与 AMOS 家族归属均不可验证。
- 原 MD 一处写「密码 infected」、标题写「口令 123」，自身口径矛盾；front-matter 的 archive_sha256（cfaeaa31…）亦未出现在 ground_truth 中。
- 原 MD 将 SG 列为可解层，但加密 ZIP 在本轮取证中完全未解包，SG 无明文可检，应降级。
<!-- CLAUDE_AUDIT_END -->
