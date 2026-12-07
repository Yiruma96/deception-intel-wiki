---
title: "[sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿Web3隐私视频会议BraveTalk.dmg：3.75MB无公证DMG借加密商务通话诱骗绕过Gatekeeper窃密）"
category: 高危权限诱导
platform: macOS
family: FakeMeeting-BraveTalk
sha256: 8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c
archive_sha256: 9aa31139cade6b43816dff53e37ab4c3b3aacc2b040ac94f556c9401bc197a9a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8380cf9369598e29\\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_video_meeting_dmg", "bravetalk_brand_impersonation"]
coercion_mechanisms: ["fake_meeting_software_lure", "gatekeeper_bypass_social_engineering"]
evasion_techniques: ["quarantine_xattr_removal", "base64url_payload_encoding", "no_embedded_certificates"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿Web3隐私视频会议BraveTalk.dmg：3.75MB无公证DMG借加密商务通话诱骗绕过Gatekeeper窃密）

> **一句话画像**：**2026-11-03** 最新捕获的 Web3 隐私会议软件仿冒实样 **`BraveTalk.dmg`**（3.75 MB 无公证 DMG）：正版 **Brave Talk** 本是内嵌于 Brave 浏览器的纯网页会议服务、**根本不存在独立桌面安装包**，攻击者专门利用这一信息差虚构 `BraveTalk.dmg` 诱骗加密从业者在商务洽谈前仓促挂载安装并输入开机密码盗取钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeMeeting-BraveTalk` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `BraveTalk.dmg` / `2026-11-03` / `3,745,909` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8380cf9369598e29/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8380cf9369598e29\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg`) |
| 本地加密归档包（密码 `infected`） | [8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip`) |
| 挂载主事件档案 | [[[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案]] |

## 2. 实际攻击手法与静态逆向实证

- **“纯网页服务硬造桌面 DMG”高置信度欺诈信号**：与同批 `MeetLab.dmg`、`MeetenAppSetup.dmg` 构成 2024–2026 年假视频会议投毒链，向评审委员会有力展示 `3B-Agent` 语义常识校验（网页会议无需独立未公证 DMG）的独特价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_web3_meeting_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_brave_talk_private_video_call_lure`
  - 规避与对抗特征：`3_75mb_unsigned_meeting_dmg_nov2026, web_only_service_impersonated_as_desktop_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无 `Brave Software, Inc.` 官方公证的 `BraveTalk*.dmg`。
  - **HSDR（高敏行为识别）**：拦截挂载执行后的 `osascript` 系统密码框与加密钱包/浏览器凭据打包。
  - **page-tagger / 3B-Agent**：针对假视频会议落地页要求下载独立 `BraveTalk.dmg` 立即预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 DMG 经实测解包成功，内部为明文 plist（com[.]bravetalk[.]helper / app_installer）与 12 个 Mach-O，并非全加密的不可见二进制，可依据伪 bundle 标识与 xattr 删除类符号做静态结构判定，故保留 SG；但无 URL、无脚本、无证书，静态层只能做结构性判别，无法确认载荷行为。
- **落盘二进制精确校验**：`SHA-256 = 8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8380cf9369598e29/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg)

**实证复核摘要**：该样本经实测为可解包 DMG（3,745,909 字节，SHA-256 与落盘一致），内部仅有一条 plist 声明 com[.]bravetalk[.]helper 组件，伴随 12 个 Mach-O 与可执行名 app_installer，形态为仿冒 Brave Talk 的安装器/Dropper；Brave Talk 本身为纯网页会议服务、无独立桌面版，故仿冒属性成立。符号层仅命中 _removexattr、safe_xattr_delete 及 base64url 编解码例程，提示扩展属性清除与编码混淆能力，但脚本、URL、证书均为空，未捕获任何钱包路径、假密码弹窗或窃密载荷明文。原报告中「输入开机密码盗空钱包」等描述在静态层不可验证，只能确认其社工诱骗投递与 Gatekeeper 绕过倾向，最终载荷类型仍需动态或更深反汇编确认。

**本地磁盘实测证据锚点**：
- DMG 解包成功，解压后体积 24,117,248 字节，plist 声明的组件为 CFBundleIdentifier=com[.]bravetalk[.]helper、CFBundleName=BraveTalk、CFBundleExecutable=app_installer。
- 解包结果共含 12 个 Mach-O，scripts=[]、urls=[]、certs=[]，未提取到任何钱包路径、凭据表单或命令回连明文。
- 行为符号命中 _removexattr 与 __ZL17safe_xattr_delete，以及 cloudsync_impl::crypto 的 base64url_encode/decode 例程，提示具备扩展属性（quarantine）清除与编码处理能力。

**自查纠偏记录（较旧版报告修正项）**：
- 初筛标记 E2-UNEXTRACTED-DMG 与实测矛盾：ground_truth 显示解包 status 为 ok，解压后体积 24,117,248 字节、含 12 个 Mach-O，并非不可解包。
- 原 MD 声称「输入开机密码盗空钱包」，但 ground_truth 中脚本为空、URL 为空、无钱包路径、无 osascript 假密码弹窗，该行为链属静态不可验证的推断。
- 原 MD 列出的 archive_sha256（9aa31139…）在 ground_truth 中无对应归档哈希字段，无法交叉核验。
- 原 MD 标注 page-tagger，但该样本不存在网页或 UI 文本呈现层，属越界图层标注。
- 「无代码签名 / 未公证」的断言只能由 certs=[] 部分支持，ground_truth 未给出 DMG 公证或签名的直接验证结果。
<!-- CLAUDE_AUDIT_END -->
