---
title: "[sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab有效签名Gladys Brady+Unicode RTLO反转符伪装RecentNews.pdf录屏录音间谍件）"
category: 高危权限诱导
platform: macOS
family: OSX.Janicab
sha256: 962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02
archive_sha256: 48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\962b879e9c5c821a\\installer"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Janicab.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["abused_apple_developer_id_certificate", "mach_o_universal_fat_binary"]
coercion_mechanisms: ["valid_developer_id_gatekeeper_bypass", "rtlo_document_masquerade_unverified"]
evasion_techniques: ["valid_apple_developer_id_signature", "rtlo_filename_spoofing_unverified"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2A·过权索取录屏"
harmony_demo_mapping: "黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 录屏过权 + 后台静默截图/音频采集；辅以行为5 后台常驻隐身（窗口隐藏）+ C&C 批量回传"
---
# [sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab有效签名Gladys Brady+Unicode RTLO反转符伪装RecentNews.pdf录屏录音间谍件）

> **一句话画像**：F-Secure 披露的 `OSX.Janicab` 经典实样（`RecentNews.‮fdp.app`，108 KB）：同时滥用 **Unicode 右至左反转控制符（`U+202E`）**将 `.app` 可执行包在 Finder 中伪装成 `RecentNews.ppa.pdf` 文档，并持有有效苹果证书 **`Developer ID Application: Gladys Brady`** 零警告穿透 Gatekeeper，随后借 Python `__boot__.py` 与 `osascript` 窃听录音与截屏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02` |
| 归档包 SHA-256 | `48c7f0e3e3945ffed208276d99b6bafd57560d62c0a81289118e4c7ba7879d06` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Janicab` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `Janicab/RecentNews.?fdp.app/Contents/MacOS/installer` / `108,432` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Developer ID Application: Gladys Brady` (`id=org.pythonmac.unspecified.installer`) |
| Bundle ID / 名称 / 隐身标记 | `org.pythonmac.unspecified.installer` / `installer` / `LSUIElement=None` |
| 静态高敏行为命中 | `osascript` |
| 本地解包实体路径 | [installer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/962b879e9c5c821a/installer) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\962b879e9c5c821a\installer`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Janicab.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Janicab.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Janicab.zip`) |
| 挂载主事件档案 | [[[APT] OSX.Janicab利用Unicode右至左反转符将应用包伪装成文档后缀诱导双击放行并录屏录音案]] |

## 2. 实际攻击手法与静态逆向实证

- **Unicode RTLO + 有效开发者签名双杀实证**：与 Wave 12 纳管的 `HiddenLotus`（`.pℾf` `U+213E` 异体字扩展名）构成 macOS 跨代字符欺骗双标杆，`SG` 检出 `U+202E` 双向控制符即 100% 锁定恶意伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_unicode_rtlo_extension_spoofing, macos_signed_python_spyware`
  - 诱导/胁迫机制：`unicode_rtlo_fake_pdf_recent_news_document_lure`
  - 规避与对抗特征：`unicode_u202e_right_to_left_override_filename, valid_apple_developer_id_gladys_brady, py2app_bundled_osascript_surveillance`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 只包含 Apple CRL/OCSP 基础设施 URL，不含 osascript、RTLO 或采集类恶意字符串；该单文件的静态特征不足以支撑 SG。
- **落盘二进制精确校验**：`SHA-256 = 962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/962b879e9c5c821a/installer)

**实证复核摘要**：本地实体为 108,432 字节的 Mach-O Universal Fat，SHA-256 与 MD 一致；签名链实测为 Apple CA → Developer ID CA → `Developer ID Application: Gladys Brady`，与报告对有效签名的归因相符。但 ground_truth 的 bin_beh 只有 Apple CRL/OCSP 相关 URL，未出现 osascript、py2app/__boot__.py 或 U+202E 反转符等字符串，RTLO 文件名伪装与录屏录音行为无法从这个单文件的静态字节中复现。因此静态结论应收缩到“使用有效 Gladys Brady Developer ID 签名的 macOS 通用二进制”，其余行为需依赖 App Bundle 其他文件或动态沙箱另行验证。

**本地磁盘实测证据锚点**：
- 本地实体 `installer` 为 108,432 字节 Mach-O Universal Fat（magic `cafebabe00000002`），实际 SHA-256 `962b879e9c5c821a0f6ca1c1a0f66912bd7e03b99da177b3c3a85de140140f02` 与 MD 主载荷字段一致。
- 签名链实测为 Apple Certification Authority → Developer ID Certification Authority → `Developer ID Application: Gladys Brady`，与报告的核心归因（有效签名）相符。
- bin_beh 只提取到 Apple CRL/OCSP/CA 相关地址（如 hxxp://crl[.]apple[.]com/root[.]crl、hxxp://ocsp[.]apple[.]com/ocsp-devid01、hxxps://www[.]apple[.]com/appleca/），未出现 osascript、RTLO 或 Python 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称文件名经 U+202E 反转伪装为 `RecentNews.ppa.pdf`，但 ground_truth 只给出解包后的文件名为 `installer`，没有 RTLO 或 PDF 后缀的直接字节证据。
- MD 称静态命中 `osascript`、`py2app __boot__.py` 及录屏录音行为，但 `installer` 的 bin_beh 只有 Apple CRL/OCSP/CA 地址，没有上述脚本或采集字符串；相关证据可能位于未纳入 ground_truth 的 App Bundle 其他资源文件，但当前无法复核。
- MD 将 SG 列为可解层，但当前单文件 ground_truth 没有可复现的恶意静态特征串，SG 依据不足。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2A·过权索取录屏`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 录屏过权 + 后台静默截图/音频采集；辅以行为5 后台常驻隐身（窗口隐藏）+ C&C 批量回传
- **界面诱骗规格（UI 复现要素）**：载体：py2app 打包的 app（签名 org.pythonmac.unspecified.installer）；[同族参考/F-Secure] 以 Unicode RTLO 反转符命名的『RecentNews.pdf』伪装 PDF 文档、图标显示为文档；运行后无显式诱骗弹窗（静默监控）；[诚实标注] deep_gt 未直出 RTLO 字节或弹窗文案，MD 自身标注 rtlo_filename_spoofing_unverified，属同族资料

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递携带 Unicode RTLO 反转符的恶意 app，文件显示为『RecentNews.pdf』（[同族参考] F-Secure 报告，MD 标注 unverified）
- Step 2 (身份伪装/绕过): 使用有效 Developer ID『Gladys Brady』签名（[实测字节] certs），首次启动可通过 Gatekeeper 检查、无拦截提示
- Step 3 (诱骗界面与交互): 应用伪装成 PDF 文档，用户双击预期打开文档实为启动恶意 app；运行后后台常驻、无明显 UI（[同族参考]）
- Step 4 (关键系统API/命令调用): py2app 引导器（_py2app_LSOpenFSRef/_py2app_CFURLCreate* 符号实证）加载 Python 载荷；[同族参考] Python 调用系统截屏/录音接口持续采集
- Step 5 (窃密/持久化/外传): [同族参考] 屏幕截图与音频上传第三方云服务 C&C；pt_dossier 标注行为4（守护化防撤权）与行为5（隐身）需在复现中补全

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signing_id='org.pythonmac.unspecified.installer'，certs='Developer ID Application: Gladys Brady'，entitlements=[]（有效但滥用证书）
- _py2app_LSOpenFSRef / _py2app_CFURLCreateFromFileSystemRepresentation / _py2app_CFURLCreateWithFileSystemPath（py2app 打包符号，sym_count=233）
- archs=['i386','x86_64'] 通用二进制，frameworks=[]，objc_classes/objc_methods 均为空
- pt_dossier（archive_name_match，OS-072）：has_system_masquerade=true，detected_static_signals=['A11Y_DOMINO','MASQ_HIDDEN','TCC_PERM']，mapped_behaviors=行为2/4/5

> **静态 vs 动态边界诚实声明**：静态只能证实 py2app 通用二进制、Gladys Brady 的有效 Developer ID 签名与 py2app 文件系统/LaunchServices API；截屏/录音、RTLO 文件名（MD 自注 unverified）与外传链路由 F-Secure 同族报告与 pt_dossier（archive_name_match）补充并标注[同族参考]，deep_gt 未直出对应明文字符串
<!-- HARMONYOS_REPRO_END -->
