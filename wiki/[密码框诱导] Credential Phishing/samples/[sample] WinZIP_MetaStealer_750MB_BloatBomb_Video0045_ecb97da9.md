---
title: "[sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9（MetaStealer 750MB膨胀炸弹实样Video_0045.mp4.zip：2.27MB高压缩比伪视频归档解压膨胀至750MB击穿杀软体积上限）"
category: 密码框诱导
platform: Windows/Archive
family: MetaStealer
sha256: ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357
archive_sha256: e061c2acc15e1dbeafd0ff1f4938d7fd78522003f7dc3feca1d4ce04d299c7cd
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecb97da92850d3fc\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ecb97da92850d3fc9d5b741af12a2fd9953c4415cd5e31e7cb1bcfaec7f42357.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - file_size_inflation_av_evasion_archive
  - credential_stealer_double_ext_lure
coercion_mechanisms:
  - fake_video_0045_mp4_zip_curiosity_lure
evasion_techniques:
  - 750mb_null_padding_bloat_bomb_330x_compression
  - double_extension_mp4_zip_spoofing
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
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
