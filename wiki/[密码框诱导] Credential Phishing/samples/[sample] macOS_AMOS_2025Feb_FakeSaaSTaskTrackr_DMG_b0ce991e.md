---
title: "[sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e（2025-02-26 AMOS虚构办公协作软件TaskTrackr.dmg：636KB无公证DMG借求职面试/项目协作诱骗Mac员工运行窃密）"
category: 密码框诱导
platform: macOS/DMG
family: AMOS-FakeSaaS
sha256: b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e
archive_sha256: 4c5db965e88f4fc1b4fb772936020dfe73ca52786b51756caedb05f5a80efcb5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0ce991e5088e585\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fictitious_saas_app_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - fictitious_tasktrackr_collaboration_app_lure
evasion_techniques:
  - 636kb_unsigned_fake_saas_dmg
  - brand_new_unlisted_fictitious_product_evasion
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e（2025-02-26 AMOS虚构办公协作软件TaskTrackr.dmg：636KB无公证DMG借求职面试/项目协作诱骗Mac员工运行窃密）

> **一句话画像**：**2025-02-26** 捕获的虚构 SaaS 产品主题 `AmosStealer` 实样 **`TaskTrackr.dmg`**（635.7 KB 无公证 DMG）：攻击者不再仿冒知名大厂软件，而是凭空虚构一款名为 **`TaskTrackr`** 的任务协作应用（搭配仿制官网与招聘/外包测试话术），专门规避“头部知名品牌签名校验白名单”，诱导远程办公人员挂载运行后窃取企业凭据与钱包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS-FakeSaaS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `TaskTrackr.dmg` / `2025-02-26` / `635,721` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b0ce991e5088e585/b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0ce991e5088e585\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg`) |
| 本地加密归档包（密码 `infected`） | [b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **“虚构全新冷门 SaaS 品牌”绕过头部品牌白名单**：证明端侧 `SG` 不能只保护前 100 名知名软件，必须对所有无公证、小体积（< 2 MB）且含窃密/弹窗原语的陌生 DMG 施加普适拦截策略。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fictitious_saas_app_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`fictitious_tasktrackr_collaboration_app_lure`
  - 规避与对抗特征：`636kb_unsigned_fake_saas_dmg, brand_new_unlisted_fictitious_product_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对全新零信誉、无 Apple Developer ID 公证且体积仅 636 KB 的未知协作软件 DMG 执行深度解包与高危标定。
  - **HSDR（高敏行为识别）**：拦截运行后的系统密码窗弹窗与钥匙串/浏览器数据库打包。
  - **3B-Agent**：在远程面试/外包要求安装无公证冷门协作 DMG 时给出强提醒。
