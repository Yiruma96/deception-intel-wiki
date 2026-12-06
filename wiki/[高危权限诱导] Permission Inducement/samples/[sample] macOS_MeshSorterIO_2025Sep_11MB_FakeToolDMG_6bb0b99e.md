---
title: "[sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（2025-09-06 仿专业软件meshsorterio[.]com 11.5MB无公证DMG实样：大体积虚构SaaS/3D工具磁盘映像绕过轻体积筛选）"
category: 高危权限诱导
platform: macOS/DMG
family: MeshSorterIO-DMG
sha256: 6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac
archive_sha256: 5c5e09dcc4751489212eaf8ee5e5bb9c93a48f5e3696bc677b915e1e4c01c1db
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6bb0b99e9d179bcc\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fictitious_pro_tool_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - meshsorterio_fictitious_professional_app_lure
evasion_techniques:
  - 11_5mb_realistic_sized_unsigned_dmg
  - dedicated_saas_landing_domain_meshsorterio_com
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（2025-09-06 仿专业软件meshsorterio[.]com 11.5MB无公证DMG实样：大体积虚构SaaS/3D工具磁盘映像绕过轻体积筛选）

> **一句话画像**：**2025-09-06** 捕获的专用落地页虚构专业软件实样（11.52 MB 无公证 DMG，关联专属站点 **`meshsorterio[.]com`**）：与早期不足 1 MB 的轻量假 DMG 不同，该团伙将镜像体量刻意做大至 **11.5 MB** 并配套独立 `.com` 官网包装成专业 3D/网格处理工具，规避“小体积假镜像”静态筛选并诱骗目标绕过 Gatekeeper 执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MeshSorterIO-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg` / `2025-09-06` / `11,519,831` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, meshsorterio-com` |
| 本地解包实体路径 | [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bb0b99e9d179bcc/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6bb0b99e9d179bcc\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg`) |
| 本地加密归档包（密码 `infected`） | [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **从 200 KB 轻壳到 11.5 MB 逼真体量 DMG 的演进**：验证了不能仅靠 `< 1 MB` 单一阈值识别假软件，必须以“Apple 官方公证链缺失 + 运行期高敏行为（`HSDR`）”为双底座。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fictitious_pro_tool_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`meshsorterio_fictitious_professional_app_lure`
  - 规避与对抗特征：`11_5mb_realistic_sized_unsigned_dmg, dedicated_saas_landing_domain_meshsorterio_com`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对新注册低信誉独立域名下载且完全无 Apple 公证的 11.5 MB 陌生工具 DMG 强制沙箱/高危标定。
  - **HSDR（高敏行为识别）**：拦截运行期密码弹窗、TCC 诱导及浏览器/钱包数据读取。
  - **3B-Agent**：结合新域落地页与无公证安装包在挂载打开时提示风险。
