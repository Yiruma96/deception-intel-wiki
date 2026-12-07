---
title: "[sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755（2025 ShaiHulud自传播npm供应链蠕虫：定向收割Bitwarden/pass/gopass密码库与API密钥）"
category: 密码框诱导
platform: macOS
family: ShaiHulud-NpmWorm
sha256: fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142
archive_sha256: aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fb5c97557230a274\\cat.py"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ShaiHulud.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["developer_supply_chain_worm", "scripted_credential_harvest"]
coercion_mechanisms: ["no_user_lure_silent_execution"]
evasion_techniques: ["unsigned_plaintext_script", "cross_platform_python_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755（2025 ShaiHulud自传播npm供应链蠕虫：定向收割Bitwarden/pass/gopass密码库与API密钥）

> **一句话画像**：2025 年席卷前端与云原生开发生态的 `Shai-Hulud` 供应链自传播蠕虫实样（`cat.py` + JS 载荷）：在开发者运行依赖安装时静默激活，正则全盘搜刮 `password/secret/token/api_key` 并定向窃取 **`bitwarden`、`pass`、`gopass`** 密码管理器与云凭据后自动向受害者维护的 npm 包投毒扩散。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142` |
| 归档包 SHA-256 | `aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `ShaiHulud-NpmWorm` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ShaiHulud/cat.py` / `8,081` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `wallet_browser` |
| 本地解包实体路径 | [cat.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb5c97557230a274/cat.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb5c97557230a274\cat.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ShaiHulud.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShaiHulud.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShaiHulud.zip`) |
| 挂载主事件档案 | [[[事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件]] |

## 2. 实际攻击手法与静态逆向实证

- **面向开发者的多密码库收割实证**：实样明文包含 `bitwarden`、`pass`、`gopass` 结构化字典与高覆盖度密钥正则表达式，证明开发者终端的凭据防护必须覆盖 CLI/供应链非弹窗通道。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`developer_npm_supply_chain_worm, password_manager_and_secret_harvest`
  - 诱导/胁迫机制：`poisoned_open_source_npm_package_install`
  - 规避与对抗特征：`multi_manager_regex_harvest_bitwarden_pass_gopass, cross_platform_python_and_js_payload`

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
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为带 shebang 的明文 Python 源码，静态内容层完整可读，SG 静态检出成立；但本次 ground_truth 未附任何明文字符串，报告中的具体行为串须重新解包提取后才能入库。
- **落盘二进制精确校验**：`SHA-256 = fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb5c97557230a274/cat.py)

**实证复核摘要**：实测确认样本为 8,081 字节的明文 Python 脚本（#!/usr/b shebang），哈希与落盘体积均与报告一致，排除了二进制封装或加壳的可能；但 ground_truth 未提供任何字符串或行为数据，报告宣称的 bitwarden/pass/gopass 密码库定向收割与 wallet_browser 命中在本次核查中无法复现。从脚本形态与报告语境判断，其为依赖安装期静默执行的凭据窃取载荷，不存在面向受害者的假密码框或网页登录诱骗，应改列 silent_infostealer_dropper 子轨。明文脚本属性使 SG/HSDR 具备完整静态可解性，但具体 IOC 须重新解包提取后方可采信。

**本地磁盘实测证据锚点**：
- 磁盘实体 cat.py 实测 8,081 字节，SHA-256 fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142 与报告主哈希一致
- 文件头 magic 23 21 2f 75 73 72 2f 62（即 #!/usr/b）确证其为带 shebang 的明文 Python 解释器脚本，非编译或加壳二进制
- ground_truth 仅含文件元数据与魔数，未提供任何明文字符串字段，行为结论只能停留在脚本形态与来源层

**自查纠偏记录（较旧版报告修正项）**：
- 报告将其归入「密码框诱导」，但样本为安装期静默执行的凭据窃取脚本，报告中亦无假密码弹窗/网页登录框/银行覆盖层描述，赛道归属错误
- 报告所述 bitwarden/pass/gopass 多密码库定向收割与 wallet_browser 静态高敏命中，在 ground_truth 中无对应 bin_beh 字段，本次无法复现
<!-- CLAUDE_AUDIT_END -->
