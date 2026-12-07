---
title: "macOS AmosStealer installer.dmg（2.66MB 滥用 gofile[.]io 外链加载伪装背景图实样）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer"
sha256: 5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7
archive_sha256: "3c479f1612beed5ac8653926fb44bff76740bfd23f3726d9e7b1c5ba96469866"
first_seen: "2024-04-26"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5e4346270c59a09c\\installer.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip"
attack_surface: ["macOS-DMG-install", "gofile-cloud-download", "multi-Mach-O-payload"]
coercion_mechanisms: ["fake-installer-visual-coaching", "remote-background-image-lure"]
evasion_techniques: ["UDIF-zlib-block-compression", "remote-lure-asset-fetch", "Mach-O-payload-in-DMG-container"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A（ArkUI CustomDialog 假系统密码框）复现目标，叠加黑5（侧载包名冒充系统组件）与「远程素材拉取型」安装器外观：演示从云端取背景图拼装高仿真安装界面 → 假安装器签名 → 索密模态框"
---
# macOS AmosStealer installer.dmg（2.66MB 滥用 gofile[.]io 外链加载伪装背景图实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7` |
| **原始交付文件名 / 归档** | `installer.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-04-26`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `2,727,934` 字节 |
| **本地落盘路径（永久留存）** | [installer.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5e4346270c59a09c/installer.dmg) |
| **本地归档路径** | [5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip) |
| **父级事件档案** | [[[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串]] |

## 2. 核心发现摘要

2024-04-26 捕获的 `AmosStealer` 2.66 MB `installer.dmg`（`5e434627`），经块级解压（993 KB）在卷内提取出直接指向免费网盘的外部资产链接 **`hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`** 以及 `Chrome`、`.1.dylib`、`www.app` 痕迹，揭示 MaaS 打包流水线通过第三方网盘动态托管诱导背景图的工程化特征。

## 3. 逆向与静态结构实证

- 云存储诱饵托管：解压流显式包含 `hxxps://store15[.]gofile[.]io/.../backm[.]png`，反映出构建脚本在制作 DMG 窗口诱导指引图时直接从 `gofile[.]io` 拉取或引用背景素材，留下极高辨识度的黑产供应链指纹。
- 标准 AMOS 骨架：包含 `.1.dylib`、`com.apple.app`、`www.app` 与 `Chrome` 凭据目录目标，无 Apple 开发者证书。
- 2.66 MB 中等体量：位于迷你加载器（48–125 KB）与重型运行时包（15–68 MB）之间，主要包含双架构窃密体与高分引导图。

## 4. 完整诱导与攻击链还原

通过搜索广告诱导下载 `installer.dmg` -> 挂载卷展示定制安装指引图引导绕过 Gatekeeper -> 启动无签名窃密体采集 Chrome 凭据与系统钥匙串。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Cloud-Storage-Abuse`
- **诱导心理机制**：`fake-installer-visual-coaching`, `cloud-hosted-lure-assets`
- **对抗逃逸特征**：`gofile-io-asset-hosting`, `2.6mb-dmg-packing`, `hfs-zlib-compression`
- **分层落地判定**：`SG` 针对 DMG 解压内容中出现 `gofile.io` 等高风险匿名网盘下载链与 `.1.dylib`/`www.app` 模板组合直接预警；`HSDR` 与 `page-tagger` 在挂载执行阶段阻断伪系统密码弹窗与浏览器凭据库读取。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 经 UDIF zlib 块解压后仅呈现 3 个 Mach-O 与一条 gofile 外链，ground_truth 未提取到任何明文行为字符串（无 osascript、密码提示、钥匙串相关文本），静态门控缺少可验证的字节级判定依据，故不纳入 SG。
- **落盘二进制精确校验**：`SHA-256 = 5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5e4346270c59a09c/installer.dmg)

**实证复核摘要**：落盘 installer.dmg 实测 2,727,934 字节、SHA-256 与 MD 一致，UDIF 解包成功并经 0x80000005 zlib 块解压至 4,012,032 字节，卷内含 3 个 Mach-O，无脚本、证书与 plist，唯一外链指向 gofile[.]io 的 backm.png，与远程背景图伪装安装器的手法吻合。该样本按目录归类与家族叙事属 macOS 假密码弹窗窃密链路，但 ground_truth 未提供 Mach-O 内部行为字符串，无法字节级证实密码弹窗与钥匙串窃取，静态结论应严格限定在容器结构与外链层面。样本本身非良性误报，但原 MD 的解压体积与行为断言需按实测证据重写。

**本地磁盘实测证据锚点**：
- 落盘样本 installer.dmg 实测 2,727,934 字节，SHA-256 为 `5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7`，与 MD 声明一致。
- UDIF 解包状态 ok，块类型含 0x80000005（zlib 压缩数据）与 0xffffffff（终止块），解压总体积 4,012,032 字节；卷内 Mach-O 计 3 个，脚本、证书、plist 均为 0。
- 卷内唯一外链为 `hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`，与『gofile 外链伪装背景图』叙事吻合（已 defang）。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称『块级解压（993 KB）』，而 ground_truth 实测解压总体积为 4,012,032 字节（约 3.83 MiB），压缩块与解压卷总量的口径不一致，需在报告中区分并更正。
- 原 MD 以 AmosStealer 假密码弹窗窃密为核心叙事，但 ground_truth 仅验证到 3 个 Mach-O 与一条 gofile backm.png 外链，未提取到 osascript/SwiftUI 密码弹窗或钥匙串读取等行为字符串，该行为层未被字节级证实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A（ArkUI CustomDialog 假系统密码框）复现目标，叠加黑5（侧载包名冒充系统组件）与「远程素材拉取型」安装器外观：演示从云端取背景图拼装高仿真安装界面 → 假安装器签名 → 索密模态框
- **界面诱骗规格（UI 复现要素）**：【实测字节】DMG 带 has_bg_image=true 且样板命名指向 installer.dmg，plists 为空，安装界面完全依赖背景图 + Applications 拖拽引导；【同族参考】双击后由内层 Mach-O 经 osascript 弹出系统口令框，话术沿用 Required System Upgrade / Required App Helper 模板，输入框 hidden answer 密文回显，仅保留 Continue 并循环 dscl 校验；因 scripts 与 high_value_strings 均为空，界面文案无法从静态明文断言，须标注同族参考

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): installer.dmg（2.66MB→解压 4,012,032 字节），背景图不随包内置而是运行时从 gofile[.]io 外链拉取，形成「云端拼装安装界面」的动态外观，规避静态图片哈希检测
- Step 2 (身份伪装/绕过): 三切片统一 ad-hoc 签名 setup-555549445952f5ed9e9c32c9bb245148f74802f0（setup- 前缀冒充官方安装器），携带 com.apple.application-identifier；因非公证签名必然触发 Gatekeeper，依赖用户右键→仍要打开完成 DMG 侧载绕过
- Step 3 (诱骗界面与交互): [同族参考] 运行后以 osascript display dialog 弹出高仿系统口令框，话术为升级/录制授权语境，仅 Continue 可点，错误口令重弹
- Step 4 (关键系统API/命令调用): 导入 _popen 与 _system 执行 shell 链（去隔离、清理、部署），[同族参考] 配合 dscl . authonly 对用户口令做真伪校验
- Step 5 (窃密/持久化/外传): [同族参考] 采集钥匙串、浏览器凭据与钱包目录并打包回传 C2（本次静态未提取到 URL 明文）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg = {status: ok, decompressed_bytes: 4,012,032, has_bg_image: true, plists: [], scripts: [], dmg_strings: []}（脚本与 plist 均空，构成静态边界）
- inner_machos 三切片（x86_64 ×2 + arm64）api_symbols = [__ZNSt3__120__throw_system_errorEiPKc, _popen, _system]，sym_count 均为 161
- code_sig = {signed: true, adhoc: true, signing_id: "setup-555549445952f5ed9e9c32c9bb245148f74802f0", entitlements: ["com.apple.application-identifier"]}
- pt_dossier 精确同族命中 M1A-01（行为1A · 原生/脚本高仿系统密码框，harmony_demo_id 黑 1A ArkUI CustomDialog）

> **静态 vs 动态边界诚实声明**：可静态确证的部分为 DMG 结构（含背景图但无脚本、无 Info.plist）、三切片 ad-hoc 签名与 setup- 假安装器身份、以及 _popen/_system 命令执行能力；osascript 弹窗原文与 dscl 校验环节在本包内无静态明文字节（scripts 与 high_value_strings 全空），完全依据 pt_dossier 同族档案与 AMOS 家族已知行为补充，已逐条标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
