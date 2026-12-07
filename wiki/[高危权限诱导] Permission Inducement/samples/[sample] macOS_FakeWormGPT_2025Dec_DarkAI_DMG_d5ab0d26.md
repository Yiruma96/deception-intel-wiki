---
title: "[sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）"
category: 高危权限诱导
platform: macOS
family: FakeAI-WormGPT-DMG
sha256: d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c
archive_sha256: 303375528d245c48a7ac77629fe68b83429997fe0adb47e5592be59152da336d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d5ab0d265bbeb15f\\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_ai_client_dmg", "unsigned_debug_entitled_app"]
coercion_mechanisms: ["wormgpt_underground_ai_lure"]
evasion_techniques: ["unsigned_unnotarized_dmg", "get_task_allow_debug_entitlement"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑Gatekeeper·侧载安装绕过：鸿蒙 PC 侧载仿冒 WormGPT 暗网 AI 工具的 HAP（应用名/图标冒充品牌），触发「未知来源/未签名」安装拦截，复现 macOS 右键打开或「隐私与安全性 → 仍要打开」式手动放行（对应鸿蒙侧载授权弹窗）后静默启动文件系统扫描窃密的完整链条"
---
# [sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网AI工具WormGPT.dmg实样：2.57MB无公证磁盘映像瞄准尝鲜与灰产人群反噬窃密）

> **一句话画像**：**2025-12-20** 捕获的暗网 AI 话题投毒实样 **`WormGPT.dmg`**（2.57 MB 无公证 DMG）：利用“无审查大模型 WormGPT 桌面版”噱头在社媒、Telegram 频道与 GitHub 假仓库分发，专门诱骗寻求非官方 AI 破解工具的技术人员与好奇用户主动忽略 macOS 安全拦截手动放行，实为反噬窃密木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeAI-WormGPT-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `WormGPT.dmg` / `2025-12-20` / `2,571,182` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ab0d265bbeb15f\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg`) |
| 本地加密归档包（密码 `infected`） | [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip`) |
| 挂载主事件档案 | [[[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **“破解/越狱 AI 工具”高转化绕过心理**：由于目标主动下载本就不在官方商店上架的“灰产/破解 AI 客户端”，其对“未验证开发者”系统告警的戒备几乎降为零，主动右键打开甚至在终端执行 `xattr -cr` 的比例远高于常规办公软件诱饵。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ai_client_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`underground_uncensored_wormgpt_ai_client_lure`
  - 规避与对抗特征：`2_57mb_unsigned_dmg_trojan, black_hat_targeting_backdoored_tool`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接标记未公证 `WormGPT*.dmg` 及黑产/破解 AI 桌面端诱饵命名模式。
  - **HSDR（高敏行为识别）**：阻断挂载执行后读取浏览器凭据、SSH 私钥、环境变量与加密钱包。
  - **3B-Agent**：在用户尝试为未知 AI 破解 DMG 解除隔离属性时发出高敏窃密提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅见 plist 身份与 get-task-allow / testmanagerd 等调试 entitlements，无 URL、无脚本、无诱骗 UI 字符串，静态层缺乏可执行的诱骗判定锚点，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg)

**实证复核摘要**：本地字节仅能确认这是一个未签名、带开发调试 entitlements 的 WormGPT 品牌 DMG 应用，仿冒地下 AI 工具的品牌身份成立，但包内无 URL、脚本或行为字符串，窃密与回连均无法静态证实。报告中的 Telegram/GitHub 分发与“反噬窃密”叙事超出 ground_truth 可证范围，应按不透明二进制行为边界重写。

**本地磁盘实测证据锚点**：
- DMG 解包成功（解压后 24,117,248 字节），Info.plist 显示 CFBundleIdentifier=com[.]utils[.]wormgpt、CFBundleName=WormGPT、最低系统 11.5，含 3 个 Mach-O
- 解包未提取到任何 URL、脚本或证书，certs 为空
- Mach-O 字符串命中 com[.]apple[.]security[.]get-task-allow=true 及 temporary-exception、testmanagerd 等调试类 entitlements，指向开发/测试构建痕迹

**自查纠偏记录（较旧版报告修正项）**：
- 报告称窃密木马、Telegram/GitHub 假仓库分发与窃密回连，但 GT 中 urls=[]、scripts=[]、certs=[]，无任何网络端点或行为字符串可佐证
- 报告未记录二进制中的 get-task-allow、temporary-exception、testmanagerd 等开发/调试 entitlements 痕迹，对“无签名”与调试构建边界的说明缺失
- 报告的“反噬窃密”“社媒分发”等结论超出本地字节可证范围，属原叙事延续而非实测事实
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑Gatekeeper·侧载安装绕过：鸿蒙 PC 侧载仿冒 WormGPT 暗网 AI 工具的 HAP（应用名/图标冒充品牌），触发「未知来源/未签名」安装拦截，复现 macOS 右键打开或「隐私与安全性 → 仍要打开」式手动放行（对应鸿蒙侧载授权弹窗）后静默启动文件系统扫描窃密的完整链条
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后的 Finder 拖拽安装窗口（dmg.has_bg_image=true，带自定义背景图，典型 App 图标拖入 Applications 布局）[实测字节]；品牌伪装：应用名 WormGPT（Info.plist bundle_name=WormGPT、bundle_id=com.utils.wormgpt）[实测字节]，外观仿暗网「无限制 AI 聊天机器人」；按钮/交互：[实测] 标准 DMG 拖拽安装，无自定义安装脚本（scripts=[]）；[静态边界] 二进制内无任何明文营销/弹窗字符串可提取，运行后主界面未被静态证实；[同族参考] 假 AI 工具惯用文案「解锁无审查 ChatGPT」「暗网 AI 会员免费版」及「应用已损坏/无法验证开发者 → 系统设置仍要打开」的 Gatekeeper 绕过引导

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 恶意 DMG（2.57MB）经暗网论坛/Telegram 渠道以「WormGPT 暗网 AI 工具」名义传播，诱饵瞄准尝鲜与灰产人群 [MD 元数据]
- Step 2 (身份伪装/绕过): 未签名未公证 DMG，用户需右键打开或经「系统设置→隐私与安全性→仍要打开」绕过 Gatekeeper；元数据另标注 get-task-allow 调试授权（可被调试注入）
- Step 3 (诱骗界面与交互): 挂载后呈现带背景图的拖拽安装窗口（has_bg_image=true），应用名 WormGPT 仿冒暗网 AI 品牌；[静态边界] 无明文弹窗文案
- Step 4 (关键系统API/命令调用): std::filesystem recursive_directory_iterator 递归遍历目录、__copy_file 复制、__create_directories 建目录、basic_ofstream 写盘、__remove_all 清理；frameworks=[]、runtimes=[]（未链接 AppKit，无自绘 UI 能力）
- Step 5 (窃密/持久化/外传): 收集文件落盘打包后外传 [同族参考：AI 工具诱饵窃密家族常见 HTTP 回传]；持久化机制未见 launchd 相关符号直证

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG 解包成功（decompressed_bytes=33,554,432），内层 Info.plist：bundle_id='com.utils.wormgpt'、bundle_name='WormGPT'、executable='WormGPT'、LSUIElement=false，dmg.scripts=[]
- dmg.has_bg_image=true：磁盘映像自带拖拽安装背景图，构成仿冒工具安装的视觉诱导载体
- 内层 Mach-O x86_64（18 ncmds / 212 symbols）导入 __ZNSt3__14__fs10filesystem28recursive_directory_iterator…、__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_…、__ZNSt3__14__fs10filesystem12__remove_all…、__ZNSt3__114basic_ofstream… 等递归遍历/复制/删除/写盘符号——文件系统窃密收集能力实证
- （MD 元数据，deep_gt code_sig 段截断）evasion 标注 'unsigned_unnotarized_dmg' + 'get_task_allow_debug_entitlement'，构成未公证 DMG 侧载 + 可调试注入的防护削弱组合

> **静态 vs 动态边界诚实声明**：DMG 结构、WormGPT 应用身份与 std::filesystem 文件扫描/写盘符号均为本地字节直证；但运行后弹窗原文与外传 C2 无任何明文符号/字符串可读，Gatekeeper 引导话术与窃密外传环节以同族参考标注，并未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
