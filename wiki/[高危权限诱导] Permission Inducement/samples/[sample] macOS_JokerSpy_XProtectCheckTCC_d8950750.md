---
title: "[sample] macOS_JokerSpy_XProtectCheckTCC_d8950750（JokerSpy定向后门xcc：伪装XProtectCheck探测AXIsProcessTrusted无障碍与TCC权限+sh.py远控）"
category: 高危权限诱导
platform: macOS
family: JokerSpy
sha256: d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8
archive_sha256: eddd84b54e9eac543e3f12c45ef726f417245e0488f558c19751308a15366720
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d895075057e491b3\xcc"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JokerSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_tcc_accessibility_probing
  - macos_screen_recording_and_backdoor
coercion_mechanisms:
  - fake_apple_xprotect_check_masquerade
evasion_techniques:
  - adhoc_xprotectcheck_codesign_id_spoof
  - pre_exploitation_tcc_permission_recon
  - python_http_c2_sh_py
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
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
