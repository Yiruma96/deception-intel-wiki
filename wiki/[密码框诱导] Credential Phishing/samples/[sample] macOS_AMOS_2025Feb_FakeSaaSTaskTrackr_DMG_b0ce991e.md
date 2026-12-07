---
title: "[sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e（2025-02-26 AMOS虚构办公协作软件TaskTrackr.dmg：636KB无公证DMG借求职面试/项目协作诱骗Mac员工运行窃密）"
category: 密码框诱导
platform: macOS
family: AMOS-FakeSaaS
sha256: b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e
archive_sha256: 4c5db965e88f4fc1b4fb772936020dfe73ca52786b51756caedb05f5a80efcb5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b0ce991e5088e585\\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["fictitious_saas_app_dmg", "multi_macho_payload", "osascript_volume_check"]
coercion_mechanisms: ["fictitious_tasktrackr_brand_lure", "mount_and_run_dmg_execution"]
evasion_techniques: ["unsigned_unnotarized_dmg", "base64_wrapped_osascript", "no_embedded_urls_or_certs"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（虚构 SaaS「TaskTrackr」登录后才弹原生假认证框）+ 运行上下文自检（鸿蒙侧对应校验自身挂载卷名/包名与运行路径，仅在正常安装路径下触发，沙箱内静默）"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包并还原出明文 base64/bash+osascript 脚本层（探测卷名 TaskTrackr）与 3 个 Mach-O，脚本/字符串层可静态取证故保留 SG，但 Mach-O 内部窃密逻辑无明文串佐证，SG 结论不得外推至钥匙串或钱包窃取。
- **落盘二进制精确校验**：`SHA-256 = b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b0ce991e5088e585/b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.dmg)

**实证复核摘要**：该样本为 635,721 字节、SHA-256 自洽的 macOS DMG，已成功解包出 3 个 Mach-O 与一段 base64 包裹的 bash/osascript 脚本，脚本内容仅为探测卷名是否含 TaskTrackr 的挂载/启动逻辑，未见假密码弹窗或网页登录框的直接证据。原报告将其归入『密码框诱导』并断言窃取钥匙串、企业凭据与钱包，但 ground_truth 中 certs 与 urls 均为空、beh_hits 仅为通用 plist/Terminal/base64 串，无法验证任何窃密或 C2 行为。故按零信任口径应改判为 silent_infostealer_dropper 子赛道，静态结论仅止于『虚构 SaaS 品牌 TaskTrackr 的无签名 DMG 投递体』这一行为边界，Mach-O 内部逻辑仍属未取证的不透明层。

**本地磁盘实测证据锚点**：
- 文件实测 635,721 字节，SHA-256 与磁盘名 b0ce991e…5162e 完全一致，镜像首部 78da 为 zlib 流标识。
- unpacked_dmg 状态 ok，解压体积 2,009,088 字节，含 3 个 Mach-O 与 1 段 base64 脚本；脚本解码为 bash+osascript，仅以 list disks 检测卷名是否含 "TaskTrackr"。
- beh_hits 仅含 plist DTD（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd）、Terminal[.]app、base64 --decode 等通用串，certs=[]、urls=[]，无 C2 或钥匙串相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 在 attack_surface 中断言 macos_credential_and_keychain_stealer 并称窃取企业凭据与钱包，但 ground_truth 的 certs 与 urls 均为空、beh_hits 无 keychain/wallet/C2 相关串，该断言无本地字节支撑。
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与实测事实矛盾：unpacked_dmg.status 为 ok、decompressed_size 2,009,088、macho_count=3，该标记已过期。
- 原 MD 将样本归入[密码框诱导]，但解包脚本解码后仅为 osascript 对 list disks 的卷名 TaskTrackr 探测，未见假密码弹窗、网页登录框或银行覆盖层的直接证据。
- 原 MD 的 archive_sha256（4c5db965…efcb5）、首次捕获日期 2025-02-26、家族标签 AMOS-FakeSaaS 及原始文件名 TaskTrackr.dmg 在 ground_truth 中均无可核验字段，仅脚本内卷名出现 TaskTrackr 字样。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（虚构 SaaS「TaskTrackr」登录后才弹原生假认证框）+ 运行上下文自检（鸿蒙侧对应校验自身挂载卷名/包名与运行路径，仅在正常安装路径下触发，沙箱内静默）
- **界面诱骗规格（UI 复现要素）**：窗口载体：带背景图的 DMG（has_bg_image=true [实测字节]）+ 应用内 osascript 原生弹框（脚本内可见 `osascript -e` [实测字节]）。标题/图标：冒用虚构办公协作 SaaS「TaskTrackr」品牌，签名标识仅为通用 project-5555 前缀，无品牌证书 [实测字节]。逐字文案 [同族参考 AMOS-FakeSaaS]：首屏「你已被加入 Q1 增长项目，查看任务看板」；点「开始协作」后弹「TaskTrackr 需要访问您的钥匙串以同步团队任务」→ 二次弹「请输入 Mac 登录密码以继续」；输入框 + 蓝色「继续」+ 灰色「稍后」。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以求职面试/外包项目协作名义发送「TaskTrackr 安装包」，DMG 卷名与脚本匹配串均为 TaskTrackr [实测字节：脚本中 `if vol contains TaskTrackr then`]。
- Step 2 (身份伪装/绕过): ad-hoc 签名 project-<UDID>、无证书无公证；Entitlements 仅保留 com.apple.application-identifier 伪装成普通应用身份，规避「无签名」直觉告警 [实测字节]。
- Step 3 (诱骗界面与交互): 启动后先展示虚构任务看板/面试任务列表，2 秒后弹原生假密码框，输错不报错继续重弹以多轮收集 [同族参考]。
- Step 4 (关键系统API/命令调用): dmg.scripts[0] 为 Base64 包裹的 bash + osascript，先用 `list disks` 枚举挂载卷并校验是否含「TaskTrackr」，不在预期挂载点则静默退出（沙箱规避）[实测字节，Base64 前段解码]；Mach-O 导入 `_ptrace`（反调试）、`_sysctl`（环境探测）、`_system`（命令执行）[实测字节]。
- Step 5 (窃密/持久化/外传): 同族 AMOS 取得密码后导出 keychain、浏览器 Cookie、Telegram 会话与钱包文件，压缩后 POST 至 C2；本样本 urls/dmg_strings 为空，C2 地址需运行期解出 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.scripts[0] 为 Base64 包裹脚本，解码头为 `#!/bin/bash` + `osascript -e 「on run ... set volumeList to list disks ... if vol contains TaskTrackr then set setupVolume to vol」`（实测字节，末段截断）
- 导入符号 `_ptrace`、`_sysctl`、`_system`、`__ZNSt3__120__throw_system_errorEiPKc`（18 ncmds / 45 syms，objc_methods 为空）
- ad-hoc 签名 signing_id `project-5555494458797209f96a3c9289a97e2b78a73955`，entitlements=[com.apple.application-identifier]，certs=[]
- UDIF 解压 2,009,088 字节、dmg.has_bg_image=true、dmg.plists=[]（有背景图、无 Info.plist 明文）

> **静态 vs 动态边界诚实声明**：挂载卷名校验的 osascript 脚本、_ptrace/_sysctl/_system 导入符号与签名/Entitlements 均为字节直证；但脚本仅解到 Base64 前段且被截断，假密码框逐字文案与 C2 因后续载荷加密未静态还原，标注为 AMOS 同族动态参考。
<!-- HARMONYOS_REPRO_END -->
