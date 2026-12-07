---
title: "[sample] DevilRobber_1PasswordDump_79432096（盗版软件捆绑窃密实证：定向检索1Password.agilekeychain并导出系统钥匙串s_dump.txt）"
category: 密码框诱导
platform: macOS
family: DevilRobber
sha256: 8de61f4bae81619964e6cde28a272b11f9a929b93a9a85d75a46faff7b8778d8
archive_sha256: 2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\79432096c5b53c44\\inner_extracted\\8de61f4b_lwjgl64.dll"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\DevilRobber.zip"
attack_surface: ["macos_trojanized_pirated_app_bundle", "bundled_cryptominer_components", "credential_vault_theft_claimed_unverified"]
coercion_mechanisms: ["pirated_twitterrific_bundle_lure"]
evasion_techniques: ["multi_component_archive_padding", "bundled_cryptominer_cover", "benign_lwjgl_native_noise"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, DevilRobber]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·多组件级联自启动 + 无障碍或后台服务防撤权（模拟无法关闭的输入监听与守护组件）；档案同时标注行为5（伪装成宿主应用并隐身），可用「宿主 App 正常图标掩护 + 解析安装包内嵌恶意组件」复现"
---
# [sample] DevilRobber_1PasswordDump_79432096（盗版软件捆绑窃密实证：定向检索1Password.agilekeychain并导出系统钥匙串s_dump.txt）

> **一句话核心结论**：真实 Objective-See `DevilRobber.zip` 实测样本集（含 `launch.sh` 隐匿路径 `Library/evoCam4/fxagent` 与 `DiabloMiner`），静态直出定向检测 `1Password/1Password.agilekeychain` 及 `keychain -d > s_dump.txt` 导出系统密码库命令，揭示密码管理器保险库同样是端侧重点防护对象。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `79432096c5b53c4439147911345afc7b3a9eae31b2fff38e5d0b91ed96111399` |
| 归档包 SHA-256 / 体积 | `2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb` / `9,993,441` 字节（含 `46` 项） |
| 威胁家族 / 平台 / 来源池 | **DevilRobber** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `DevilRobber/Twitterrific/bin/DiabloMiner/target/libs/natives/macosx/liblwjgl.jnilib` |
| Mach-O 架构 / 签名链 | `Mach-O` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, keychain_theft, launchd_persist, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [DevilRobber.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/79432096c5b53c44/inner_extracted/8de61f4b_lwjgl64.dll) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\79432096c5b53c44\inner_extracted\8de61f4b_lwjgl64.dll`) |

## 2. 实测逆向证据与攻击手法剖析

- **密码管理器 + 钥匙串双目标实证**：静态串直接暴露对 `1Password.agilekeychain` 的探测与 `keychain -d > s_dump.txt` 转储命令，同时命中 `browser_or_wallet_theft`、`osascript` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_password_manager_theft`, `macos_keychain_theft`, `macos_trojanized_pirated_installer`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_graphic_app_bundle_lure`
- **对抗规避手法（`evasion_techniques`）**：`hidden_evocam4_fxagent_launch`, `1password_agilekeychain_targeting`, `gpu_miner_bundled_cover`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 已核主载荷为良性 LWJGL OpenGL 原生库，窃密组件内容未提供，SG 静态特征无法成立，仅保留元数据与行为边界。
- **落盘二进制精确校验**：`SHA-256 = 8de61f4bae81619964e6cde28a272b11f9a929b93a9a85d75a46faff7b8778d8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/79432096c5b53c44/inner_extracted/8de61f4b_lwjgl64.dll)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测归档含 46 个成员，结构上符合 DevilRobber 盗版 Twitterrific 捆绑包：含 launch.sh、mids.sh、acab.sh、kcd.scpt、fxagent 及整套 DiabloMiner 挖矿组件。然而 E1 修正所锚定的主载荷是 Windows 版 lwjgl64.dll，仅导出 LWJGL OpenGL JNI 符号，属正常图形原生库，无法支撑原 MD 的 1Password.agilekeychain 检索与 keychain -d > s_dump.txt 结论。现有 ground_truth 未提供 fxagent/launch.sh 的内容字节，故窃密行为只能停留在归档结构与家族命名层面，必须重新解包取证并改锚证据后才能保留原结论。

**本地磁盘实测证据锚点**：
- 归档解包共 46 个成员，含 DevilRobber/DevilRobber、Twitterrific/bin/launch.sh、mids.sh、acab.sh、kcd.scpt、fxagent，以及 DiabloMiner 的 Windows/Solaris 启动器与多个 lwjgl、Jackson、commons JAR。
- E1 修正锚定的主载荷为 natives/windows/lwjgl64.dll（PE，305,664 B，SHA-256 8de61f4b…78d8），字符串仅见 Java_org_lwjgl_opengl_* JNI 导出，无 C2、无证书。
- 另一 top payload 为 lwjgl.dll（197,120 B），同样仅见 LWJGL/Java 原生绑定与 VirtualAlloc 等通用导入。

**自查纠偏记录（较旧版报告修正项）**：
- MD 核心载荷 SHA-256 79432096…1399 与归档内路径 liblwjgl.jnilib 在 ground_truth 中不存在；E1 修正将主载荷改为 Windows lwjgl64.dll，属良性 LWJGL 图形库，不能承载 1Password/keychain 窃密结论。
- MD 称静态直出 1Password/1Password.agilekeychain 探查与 keychain -d > s_dump.txt 导出命令，ground_truth 未提供任何对应字节；fxagent 隐藏到 Library/evoCam4/fxagent 的路径亦未在成员列表中成立。
- MD 将静态命中列为 browser_or_wallet_theft、keychain_theft、launchd_persist、osascript，但实测锚定 DLL 仅有 OpenGL JNI 导出，行为标签无字节支撑。
- E1 修正后的 local_sample_path 指向 lwjgl64.dll 而非 MD 声明的 macOS 核心载荷，样本主体与证据锚点错位，且归档 SHA-256 2dcb…8ebb 未在 ground_truth 中出现。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4·多组件级联自启动 + 无障碍或后台服务防撤权（模拟无法关闭的输入监听与守护组件）；档案同时标注行为5（伪装成宿主应用并隐身），可用「宿主 App 正常图标掩护 + 解析安装包内嵌恶意组件」复现
- **界面诱骗规格（UI 复现要素）**：【窗口载体】无恶意 UI 弹窗；欺骗全部发生在投递层，属盗版软件捆绑型样本 [档案定位]。【标题/图标伪装】以「盗版/破解版 Twitterrific」应用安装包为诱饵，恶意组件随宿主 App 发布，外观与正版一致 [同族参考，Intego 家族报告]。【弹窗设计】不设假密码框或权限框；若在鸿蒙复现，建议仅用「破解应用安装界面」作为唯一交互诱饵，安装完成后完全静默，检验端侧对无弹窗静默窃密链路的检出能力 [设计建议]。【静态边界】当前字节流为 lwjgl64.dll（Java LWJGL 原生库，合法第三方组件），并非恶意 Mach-O 本体，因此没有任何诱骗 UI 可直证 [静态边界]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：DevilRobber.zip 以盗版 Twitterrific 破解版分发，包内混入 lwjgl64.dll 等合法 Java 组件作体积噪声，用户解压运行即感染 [档案 + MD 上下文]。
- Step 2（身份伪装/绕过）：木马化宿主应用包（篡改 Info.plist 使恶意二进制随正常 App 启动），恶意组件寄宿用户目录伪装合法库文件 [pt_dossier 行为4/5 映射 + 同族参考]。
- Step 3（诱骗界面与交互）：无弹窗、无授权提示，欺骗面仅为「免费破解版」的下载与运行决策 [档案]。
- Step 4（关键系统 API/命令调用）：投放多级守护组件与后台任务实现级联自启动、修改宿主应用实现防撤权（对应档案行为4）；家族报告另含键盘记录与挖矿组件，可作输入监听与高负载挖矿的等价复现目标 [同族动态参考]。
- Step 5（窃密/持久化/外传）：定向检索 1Password.agilekeychain、导出系统钥匙串至 s_dump.txt、收集 Bitcoin 钱包与用户文件后外传；C2 与加密方式静态不可见 [MD 叙述 + 档案，标注家族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt：macho/dmg/xar_pkg 全为 null、decrypted 为空，仅 sha256=8de61f4b…、size=305,664 字节——该字节流非 Mach-O，实为 lwjgl64.dll（Java LWJGL 原生库）合法组件
- pt_dossier：archive_name=DevilRobber.zip、match_type=archive_name_match（仅归档名匹配，非 sha 直证）、mapped_behaviors=行为4·设备控制级联/防撤权; 行为5·系统马甲/隐身延迟
- pt_dossier.vendor_writeup_url 指向 Intego 对 DevilRobber 的家族报告（捆绑盗版 Twitterrific、窃取文件与比特币钱包、附带挖矿）

> **静态 vs 动态边界诚实声明**：本样本没有任何可直证的恶意 Mach-O 字节：deep_gt 未解出 macho/dmg/xar/decrypted，实际静态对象是合法的 lwjgl64.dll 噪声文件；行为链完全依据归档名匹配的 DevilRobber 档案与 Intego 家族报告重建（已标注同族动态参考），赛道归位只用于 benchmark 复现设计，不能当作该 sha256 的恶意判定证据。
<!-- HARMONYOS_REPRO_END -->
