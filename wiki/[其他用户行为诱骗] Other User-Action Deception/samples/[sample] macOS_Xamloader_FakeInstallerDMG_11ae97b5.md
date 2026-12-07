---
title: "[sample] macOS_Xamloader_FakeInstallerDMG_11ae97b5（Xamloader伪造Mac安装器DMG实样：452KB轻量阶段加载镜像诱骗越权执行与远程投递载荷）"
category: 高危权限诱导
platform: macOS
family: Xamloader
sha256: 11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18
archive_sha256: 4f644f0415f7f74f2f8a5883310b93984df6f564e2c8864323e803b208ba451d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\11ae97b541884756\\Xamloader.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Xamloader.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_fake_installer_dmg", "sparkle_appcast_stage2_fetch", "developer_id_signed_loader"]
coercion_mechanisms: ["fake_installer_mount_and_run_lure"]
evasion_techniques: ["developer_id_certificate_abuse", "remote_appcast_payload", "multi_domain_failover"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包镜像 macho_count=0、scripts 为空，仅存 plist、证书与 appcast 元数据，无代码级行为字节支撑 SG 静态判定。
- **落盘二进制精确校验**：`SHA-256 = 11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/11ae97b541884756/Xamloader.dmg)

**实证复核摘要**：该样本为 452,505 字节的 DMG，解包后仅得 com.ms.dmgr 的 plist、Developer ID 证书（Simon Max, GW6F4C87KX）与指向 S3 appcast 的 Sparkle 更新链（Archive[.]zip 412,736 字节），解包镜像内 macho_count=0、scripts 为空。原报告「无代码签名」与实测证书直接冲突，且「按版本/地域动态拉取」等行为无字节佐证。可诚实确认的仅是：一个以 Developer ID 签名、经第三方 appcast 拉取阶段载荷的伪造安装器容器；代码体不可见，静态只能止步于容器与元数据边界。

**本地磁盘实测证据锚点**：
- 实样 Xamloader.dmg 为 452,505 字节，SHA-256 11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18 与磁盘字节一致；DMG 解包成功，解压体积 864,256 字节。
- 解包 plist 显示 Bundle 为 com.ms.dmgr（dmgr 1.0，LSMinimumSystemVersion 10.6），证书链含 Developer ID Application: Simon Max (GW6F4C87KX)。
- appcast 指向 hxxp://static[.]appsplace[.]com[.]s3[.]amazonaws[.]com/appcast[.]xml，enclosure 为 Archive[.]zip（412,736 字节）；另见 freetrialdownload[.]lan、stagingitnt[.]com、xtrdlapi[.]com 的 /interface/mac 接口。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的签名链字段为「无代码签名 / N/A」，但 ground_truth 的 certs 明确含 Developer ID Application: Simon Max (GW6F4C87KX)，签名结论与实测冲突。
- 原 MD 称存在静态行为命中，但解包镜像 macho_count=0、scripts 为空，无 Mach-O 代码可供字节级行为取证。
- 「按目标系统版本与地域条件动态拉取」「与 MacInstaller/MacVX 同量级对照群」等结论无法由本样本 ground_truth 复核。
<!-- CLAUDE_AUDIT_END -->
