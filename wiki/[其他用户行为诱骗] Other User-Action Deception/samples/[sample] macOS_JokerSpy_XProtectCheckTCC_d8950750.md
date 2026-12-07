---
title: "[sample] macOS_JokerSpy_XProtectCheckTCC_d8950750（JokerSpy定向后门xcc：伪装XProtectCheck探测AXIsProcessTrusted无障碍与TCC权限+sh.py远控）"
category: 高危权限诱导
platform: macOS
family: JokerSpy
sha256: d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8
archive_sha256: eddd84b54e9eac543e3f12c45ef726f417245e0488f558c19751308a15366720
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d895075057e491b3\\xcc"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\JokerSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_fat_macho_binary", "app_bundle_executable_with_plist"]
coercion_mechanisms: ["system_component_masquerade_unverified"]
evasion_techniques: ["no_codesign_certificate_chain", "universal_fat_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_JokerSpy_XProtectCheckTCC_d8950750（JokerSpy定向后门xcc：伪装XProtectCheck探测AXIsProcessTrusted无障碍与TCC权限+sh.py远控）

> **一句话画像**：Bitdefender 披露的高级定向 macOS 后门套件 `JokerSpy` 核心实样（Universal Fat `xcc`，202 KB + `sh.py`）：临时签名 `codesign_id` 伪装为苹果安全模块 **`XProtectCheck-55554944...`**，运行即主动调用 `AXIsProcessTrusted` 与 `TCC.db` 接口输出 `Accessibility: YES / NO` 探测辅助功能与录屏权限，并由伴生 Python 后门 `sh.py` 回连 `git-hub[.]me/view.php` 接收指令。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8` |
| 归档包 SHA-256 | `eddd84b54e9eac543e3f12c45ef726f417245e0488f558c19751308a15366720` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `JokerSpy` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `JokerSpy/xcc` / `202,400` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`) |
| 静态高敏行为命中 | `a11y_ax_api, screen_or_key_capture, tcc_db_access` |
| 本地解包实体路径 | [xcc](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d895075057e491b3/xcc) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d895075057e491b3\xcc`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [JokerSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JokerSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JokerSpy.zip`) |
| 挂载主事件档案 | [[[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **面向 macOS TCC 权限的侦察模块实证**：`xcc` 二进制明文检出 `AXIsProcessTrusted`、`AccessibilityPermission`、`Accessibility: YES`、`Accessibility: NO` 及 `screen_or_key_capture`/`tcc_db_access`；配合仿 GitHub 域名 `www[.]git-hub[.]me/view.php` 构成完整侦察-控机闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_tcc_accessibility_probing, macos_screen_recording_and_backdoor`
  - 诱导/胁迫机制：`fake_apple_xprotect_check_masquerade`
  - 规避与对抗特征：`adhoc_xprotectcheck_codesign_id_spoof, pre_exploitation_tcc_permission_recon, python_http_c2_sh_py`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 只有一条 Info.plist DTD 声明，未出现 AXIsProcessTrusted、TCC、屏幕录制或 C2 等可复现的特征串，静态字节近乎不透明，因此不能虚标 SG。
- **落盘二进制精确校验**：`SHA-256 = d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d895075057e491b3/xcc)

**实证复核摘要**：本地实体为 202,400 字节 Mach-O Universal Fat（`xcc`），SHA-256 与 MD 一致；bin_certs 为空，bin_beh 只命中 Info.plist 的 Apple DTD 声明，未出现 AXIsProcessTrusted、TCC.db、屏幕录制或 `git-hub[.]me/view.php` 等报告所述字符串。因此该文件在静态字节层面近乎不透明，无法复核 Ad-Hoc 标识 `XProtectCheck-55554944...` 及 sh.py 远控链。更诚实的结论是：样本形态与命名与 JokerSpy 报道相容，但全部 TCC 探测与 C2 行为都需动态沙箱或伴生文件（sh.py）另行取证。

**本地磁盘实测证据锚点**：
- 本地实体 `xcc` 为 202,400 字节 Mach-O Universal Fat（magic `cafebabe00000002`），SHA-256 `d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8` 与 MD 一致。
- bin_certs 为空数组，未提取到证书链；MD 所称 Ad-Hoc 标识 `XProtectCheck-55554944...` 无法在 ground_truth 中复核。
- bin_beh 唯一命中的是 Info.plist DTD 声明 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd，未出现 AXIsProcessTrusted、TCC、屏幕录制或 C2 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 Ad-Hoc 签名标识 `XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`，但 ground_truth 的 bin_certs 为空，无法复核该标识；Ad-Hoc 签名通常没有证书链，因此这点不构成直接矛盾，但缺乏实证。
- MD 称静态命中 `a11y_ax_api`、`screen_or_key_capture`、`tcc_db_access` 以及 `AXIsProcessTrusted`/`Accessibility: YES/NO` 输出，ground_truth 的 bin_beh 只有一条 Apple plist DTD URL，没有上述字符串。
- MD 称有伴生的 `sh.py` 回连 `git-hub[.]me/view.php`，而 ground_truth 只覆盖 `xcc` 单文件，未包含 sh.py，C2 无法验证。
- MD 将 SG 列为可解层，但在近乎不透明的静态字节上没有恶意特征串可以支撑 SG。
<!-- CLAUDE_AUDIT_END -->
