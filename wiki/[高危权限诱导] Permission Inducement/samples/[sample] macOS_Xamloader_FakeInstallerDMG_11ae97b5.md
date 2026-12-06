---
title: "[sample] macOS_Xamloader_FakeInstallerDMG_11ae97b5（Xamloader伪造Mac安装器DMG实样：452KB轻量阶段加载镜像诱骗越权执行与远程投递载荷）"
category: 高危权限诱导
platform: macOS/DMG
family: Xamloader
sha256: 11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18
archive_sha256: 4f644f0415f7f74f2f8a5883310b93984df6f564e2c8864323e803b208ba451d
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\11ae97b541884756\Xamloader.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Xamloader.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_installer_dmg
  - macos_stage2_loader_execution
coercion_mechanisms:
  - fake_mac_app_installer_mount_and_run_lure
evasion_techniques:
  - 452kb_unsigned_dmg_wrapper
  - deferred_network_stage2_fetch
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_Xamloader_FakeInstallerDMG_11ae97b5（Xamloader伪造Mac安装器DMG实样：452KB轻量阶段加载镜像诱骗越权执行与远程投递载荷）

> **一句话画像**：macOS 阶段加载器 **`Xamloader`** 实样 `Xamloader.dmg`（452.5 KB 无签名 DMG）：以不足 500 KB 的磁盘映像壳伪装软件更新/安装包，诱导目标双击挂载并越权运行后，于后台按目标系统版本与地域条件动态拉取对应木马与流氓扩展载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `Xamloader` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Xamloader/Xamloader.dmg` / `DMG` / `452,505` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [Xamloader.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/11ae97b541884756/Xamloader.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\11ae97b541884756\Xamloader.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Xamloader.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Xamloader.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Xamloader.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `MacInstaller`/`MacVX` 构成 430–461 KB 同量级 DMG 加载器对照群**：三者体积高度集中于 430–461 KB 区间且均为无公证 DMG，典型体现“轻壳 + 云端按需投递”的商业化灰黑产加载器形态。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_installer_dmg, macos_stage2_loader_execution`
  - 诱导/胁迫机制：`fake_mac_app_installer_mount_and_run_lure`
  - 规避与对抗特征：`452kb_unsigned_dmg_wrapper, deferred_network_stage2_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对来自外部网页下载、无公证且体积异常偏小的 DMG 加载器触发沙箱/签名拦截。
  - **HSDR（高敏行为识别）**：在安装向导进程向非白名单域拉取二阶段可执行载荷或写入持久化项时实时熔断。
