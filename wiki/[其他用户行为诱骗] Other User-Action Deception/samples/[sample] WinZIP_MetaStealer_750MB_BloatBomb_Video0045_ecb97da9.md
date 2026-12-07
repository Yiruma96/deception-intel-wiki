---
title: "[sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9（MetaStealer 750MB膨胀炸弹实样Video_0045.mp4.zip：2.27MB高压缩比伪视频归档解压膨胀至750MB击穿杀软体积上限）"
category: 密码框诱导
platform: Windows
family: MetaStealer
sha256: ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357
archive_sha256: e061c2acc15e1dbeafd0ff1f4938d7fd78522003f7dc3feca1d4ce04d299c7cd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ecb97da92850d3fc\\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["archive_delivery_av_evasion", "credential_stealer_payload", "media_file_lure"]
coercion_mechanisms: ["fake_video_curiosity_lure"]
evasion_techniques: ["double_extension_scr_disguise", "zip_container_packaging"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9（MetaStealer 750MB膨胀炸弹实样Video_0045.mp4.zip：2.27MB高压缩比伪视频归档解压膨胀至750MB击穿杀软体积上限）

> **一句话画像**：典型“**超大体积膨胀炸弹（File Pumping）**”对抗实样 **`Video_0045.mp4.zip`**（`MetaStealer` / `Redline` 标签，压缩后仅 2.27 MB、解压后瞬间膨胀至 **750 MB**，压缩比超 **330:1**）：利用高重复零字节填充使恶意可执行体突破多数云沙箱与杀毒引擎的单文件扫描上限（通常 50–256 MB），同时借 `Video_0045.mp4` 伪装手机拍摄视频降低目标戒心，解压双击即窃取全量浏览器与钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/Archive` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Video_0045.mp4.zip` / `2022-04-18` / `2,273,186` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `750mb, metastealer, Redline, zip` |
| 本地解包实体路径 | [ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ecb97da92850d3fc/ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecb97da92850d3fc\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip`) |
| 本地加密归档包（密码 `infected`） | [ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip`) |
| 挂载主事件档案 | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 实际攻击手法与静态逆向实证

- **330:1 极端压缩比膨胀炸弹实证**：与本库 `Vidar` 330 MB ISO、`Kimsuky` 8.91 MB LNK、`NeedleHDRAT` 8.58 MB VBS 跨格式共同量化“体积膨胀（File Pumping）”对抗检测管线上限的普遍性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`file_size_inflation_av_evasion_archive, credential_stealer_double_ext_lure`
  - 诱导/胁迫机制：`fake_video_0045_mp4_zip_curiosity_lure`
  - 规避与对抗特征：`750mb_null_padding_bloat_bomb_330x_compression, double_extension_mp4_zip_spoofing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：无需完整解压落盘，仅读取 ZIP 中央目录头（Central Directory）检出「单一可执行成员未压缩体积 > 200 MB 且压缩比 > 50:1」即可零开销秒杀膨胀炸弹。
  - **HSDR（高敏行为识别）**：即便静态跳过大文件扫描，仍能在运行期拦截该大体积进程读取浏览器凭据库与外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅给出 ZIP 成员清单且 top_payloads 为空，未对 Video_0045.mp4.scr 做任何字节级解析，无可验证的明文行为字符串，故不纳入 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ecb97da92850d3fc/ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip)

**实证复核摘要**：该样本经磁盘字节核验为 2,273,186 字节的标准 ZIP 归档，内部仅含一个双扩展名可执行体 `Video_0045.mp4.scr` 与四张图片，呈典型的“伪视频”社工投递结构，且不存在假密码弹窗、网页登录框或银行覆盖层组件，故应从“密码框诱导”细分为静默窃密投递子轨道。原报告中 750MB 膨胀炸弹、零字节填充与 MetaStealer/Redline 家族等关键论断在 ground_truth 中均无对应实测字段支撑，属未经字节验证的情报复述。由于 `top_payloads` 为空、`.scr` 成员未被解析，本次静态深度仅达元数据加行为边界层，无法对载荷内部行为下结论。

**本地磁盘实测证据锚点**：
- 实样落盘一致：文件 `ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip`，大小 2,273,186 字节，魔数 `50 4B 03 04 14 00 00 00` 证实为标准 ZIP 容器
- 解包共 5 个成员：`Video_0045.mp4.scr` 及 `img0040.jpeg`、`img0041.jpg`、`img0065.jpg`、`img0076.jpg`，构成以伪视频与截图为诱饵的压缩包结构
- `top_payloads` 为空数组，表明本次取证未对 `.scr` 做字节级载荷分析，无法确认其真实文件类型与家族归属

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称解压后膨胀至 750MB、零字节填充、压缩比 330:1，但 ground_truth 未提供解压后总大小或填充结构，top_payloads 为空，该膨胀炸弹叙事无法在实测字节中验证
- 原报告 archive_sha256（e061c2ac…）与磁盘实样 SHA-256（ecb97da9…）不一致，且 ground_truth 无对应第二文件，存在哈希链矛盾
- 原报告归因为 MetaStealer/Redline 家族，但未解析 .scr 成员字节，家族归属缺乏本地实证；来源池名为 MalwareBazaar_MacLocal，而成员命名（.scr）为 Windows 可执行体惯例，平台与来源池标注矛盾
- 原报告 solvable_layers 含 SG，但在 .scr 未解析的情况下该层不成立；自动化标记亦指出缺失 taxonomy 字段与父事件字段
<!-- CLAUDE_AUDIT_END -->
