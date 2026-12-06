---
title: "[sample] macOS_Revir_FakeImageDMGDropper_b1e52289（OSX.Revir/Imuler伪装图像与DMG文档双载体诱点执行并拉取二阶段后门）"
category: 高危权限诱导
platform: macOS
family: OSX.Revir-Imuler
sha256: b1e52289977e72ef905e07cbec8a7fbb72706fd2450aadb90acaf5377c0be8ef
archive_sha256: 5516e5f4999ba75edaad4e860b9b4df1966c44101fa9d4f1b0d2e5a8046d7fc8
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b1e52289977e72ef\Revir.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Revir.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_media_executable_lure
  - macos_remote_stage_dropper
coercion_mechanisms:
  - fake_image_or_document_icon_double_click_lure
evasion_techniques:
  - executable_disguised_with_dmg_suffix
  - remote_russian_host_payload_fetch
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Revir_FakeImageDMGDropper_b1e52289（OSX.Revir/Imuler伪装图像与DMG文档双载体诱点执行并拉取二阶段后门）

> **一句话画像**：Intego 与 F-Secure 追踪的经典双阶段木马 `OSX.Revir / Imuler` 实样（`Revir.dmg`，188 KB）：实为无签名 Mach-O 可执行体而非磁盘映像，伪装图像/文档图标诱导双击打开展示诱饵内容的同时，从 `tarmu[.]narod[.]ru/cdmax` 拉取二阶段后门实施文档窃密与截屏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `b1e52289977e72ef905e07cbec8a7fbb72706fd2450aadb90acaf5377c0be8ef` |
| 归档包 SHA-256 | `5516e5f4999ba75edaad4e860b9b4df1966c44101fa9d4f1b0d2e5a8046d7fc8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Revir-Imuler` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Revir/Revir.A/Revir.dmg` / `188,951` 字节 |
| 载荷形态 / 签名链 | `Mach-O Mach-O` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, remote_stage_fetch` |
| 本地解包实体路径 | [Revir.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b1e52289977e72ef/Revir.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b1e52289977e72ef\Revir.dmg`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Revir.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Revir.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Revir.zip`) |
| 挂载主事件档案 | [[[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案]] |

## 2. 实际攻击手法与静态逆向实证

- **扩展名与魔数错配实证**：虽命名为 `.dmg`，文件头实为原生 Mach-O 二进制并硬编码远端下载链 `hxxp://tarmu[.]narod[.]ru/cdmax`，静态魔数与后缀一致性核验即可立即识别伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_media_executable_lure, macos_remote_stage_dropper`
  - 诱导/胁迫机制：`fake_image_or_document_icon_double_click_lure`
  - 规避与对抗特征：`executable_disguised_with_dmg_suffix, remote_russian_host_payload_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
