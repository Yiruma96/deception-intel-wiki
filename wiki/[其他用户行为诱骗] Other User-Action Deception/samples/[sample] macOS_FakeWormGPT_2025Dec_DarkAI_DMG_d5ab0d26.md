---
title: "[sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）"
category: 高危权限诱导
platform: macOS
family: FakeAI-WormGPT-DMG
sha256: d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c
archive_sha256: 303375528d245c48a7ac77629fe68b83429997fe0adb47e5592be59152da336d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d5ab0d265bbeb15f\\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_ai_client_dmg", "unsigned_debug_entitled_app"]
coercion_mechanisms: ["wormgpt_underground_ai_lure"]
evasion_techniques: ["unsigned_unnotarized_dmg", "get_task_allow_debug_entitlement"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）

> **一句话画像**：**2025-12-20** 捕获的暗网 AI 话题投毒实样 **`WormGPT.dmg`**（2.57 MB 无公证 DMG）：利用“无审查大模型 WormGPT 桌面版”噱头在社媒、Telegram 频道与 GitHub 假仓库分发，专门诱骗寻求非官方 AI 破解工具的技术人员与好奇用户主动忽略 macOS 安全拦截手动放行，实为反噬窃密木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeAI-WormGPT-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `WormGPT.dmg` / `2025-12-20` / `2,571,182` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ab0d265bbeb15f\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg`) |
| 本地加密归档包（密码 `infected`） | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip`) |
| 挂载主事件档案 | [[[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **“破解/越狱 AI 工具”高转化绕过心理**：由于目标主动下载本就不在官方商店上架的“灰产/破解 AI 客户端”，其对“未验证开发者”系统告警的戒备几乎降为零，主动右键打开甚至在终端执行 `xattr -cr` 的比例远高于常规办公软件诱饵。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ai_client_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`underground_uncensored_wormgpt_ai_client_lure`
  - 规避与对抗特征：`2_57mb_unsigned_dmg_trojan, black_hat_targeting_backdoored_tool`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接标记未公证 `WormGPT*.dmg` 及黑产/破解 AI 桌面端诱饵命名模式。
  - **HSDR（高敏行为识别）**：阻断挂载执行后读取浏览器凭据、SSH 私钥、环境变量与加密钱包。
  - **3B-Agent**：在用户尝试为未知 AI 破解 DMG 解除隔离属性时发出高敏窃密提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅见 plist 身份与 get-task-allow / testmanagerd 等调试 entitlements，无 URL、无脚本、无诱骗 UI 字符串，静态层缺乏可执行的诱骗判定锚点，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg)

**实证复核摘要**：本地字节仅能确认这是一个未签名、带开发调试 entitlements 的 WormGPT 品牌 DMG 应用，仿冒地下 AI 工具的品牌身份成立，但包内无 URL、脚本或行为字符串，窃密与回连均无法静态证实。报告中的 Telegram/GitHub 分发与“反噬窃密”叙事超出 ground_truth 可证范围，应按不透明二进制行为边界重写。

**本地磁盘实测证据锚点**：
- DMG 解包成功（解压后 24,117,248 字节），Info.plist 显示 CFBundleIdentifier=com[.]utils[.]wormgpt、CFBundleName=WormGPT、最低系统 11.5，含 3 个 Mach-O
- 解包未提取到任何 URL、脚本或证书，certs 为空
- Mach-O 字符串命中 com[.]apple[.]security[.]get-task-allow=true 及 temporary-exception、testmanagerd 等调试类 entitlements，指向开发/测试构建痕迹

**自查纠偏记录（较旧版报告修正项）**：
- 报告称窃密木马、Telegram/GitHub 假仓库分发与窃密回连，但 GT 中 urls=[]、scripts=[]、certs=[]，无任何网络端点或行为字符串可佐证
- 报告未记录二进制中的 get-task-allow、temporary-exception、testmanagerd 等开发/调试 entitlements 痕迹，对“无签名”与调试构建边界的说明缺失
- 报告的“反噬窃密”“社媒分发”等结论超出本地字节可证范围，属原叙事延续而非实测事实
<!-- CLAUDE_AUDIT_END -->
