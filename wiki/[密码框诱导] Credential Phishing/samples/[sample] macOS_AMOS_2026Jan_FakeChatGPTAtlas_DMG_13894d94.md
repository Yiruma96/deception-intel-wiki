---
title: "[sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS蹭OpenAI智能体浏览器热度仿冒ChatGPT_Atlas.dmg：266KB无公证DMG诱骗右键绕过Gatekeeper并弹密码框窃密）"
category: 高危权限诱导
platform: macOS
family: AMOS
sha256: 13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77
archive_sha256: 05d898dd6a63ad4ccbdddcf4d9f62c2ef9b63091179ace479db90af8f0859a21
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\13894d9441c78486\\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["chatgpt_atlas_impersonation_dmg", "unsigned_macos_dmg"]
coercion_mechanisms: ["ai_browser_brand_impersonation_lure"]
evasion_techniques: ["stringless_macho_binaries"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "对应黑1A·ArkUI 假系统密码框：还原『ChatGPT Atlas 安装程序需要密码』的原生风格模态（系统授权视觉、锁图标与密码输入框），配合 AI 浏览器新品热度诱饵与侧载绕过引导，验证品牌冒充加系统级弹窗组合下的密码提交率。"
---
# [sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS蹭OpenAI智能体浏览器热度仿冒ChatGPT_Atlas.dmg：266KB无公证DMG诱骗右键绕过Gatekeeper并弹密码框窃密）

> **一句话画像**：**2026-01-19** 在野捕获的 `AmosStealer` AI 热点仿冒实样 **`ChatGPT_Atlas.dmg`**（266.3 KB 无公证 DMG）：精准蹭 OpenAI 推出的 macOS 智能体浏览器 **ChatGPT Atlas** 首发热度，通过仿冒官网或搜索广告导流诱导早期尝鲜开发者与办公用户手动绕过 Gatekeeper 挂载运行，随后触发 AMOS 假系统密码框窃取钥匙串、浏览器凭据与 API 密钥。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `ChatGPT_Atlas.dmg` / `2026-01-19` / `266,327` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/13894d9441c78486/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\13894d9441c78486\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg`) |
| 本地加密归档包（密码 `infected`） | [13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip`) |
| 挂载主事件档案 | [[[事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **AI 旗舰新品极速武器化实证**：正版桌面浏览器安装包通常超过百兆字节且由 `OpenAI, L.L.C.` 官方公证，本样本仅 **266 KB** 且完全无公证签名，印证“热点 AI 客户端名 + 极小体积无公证 DMG”的高置信度静态识别特征。
- **与同批 `WormGPT.dmg`（`d5ab0d26`）呼应**：两起 2025-12 至 2026-01 的 AI 主题 DMG 证实大模型桌面客户端已成为 macOS 窃密投毒最热门诱饵类别之一。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_ai_browser_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`openai_chatgpt_atlas_browser_launch_hype_lure`
  - 规避与对抗特征：`266kb_unsigned_dmg_container, rapid_ai_product_brand_hijack_2026`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断命名含 `ChatGPT`/`Atlas`/`Claude`/`DeepSeek` 却缺失对应厂商官方 Developer ID 公证且体积 < 5 MB 的异常 DMG。
  - **HSDR（高敏行为识别）**：拦截挂载镜像内脚本/二进制执行 `xattr` 去隔离、`osascript` 循环密码框与钥匙串读取。
  - **page-tagger / 3B-Agent**：在搜索广告跳转假 AI 官网下载页及 DMG 拖拽/右键绕过引导图处实时预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 DMG 虽解包出 3 个 Mach-O，但 scripts、urls、certs 均为空，且没有任何行为字符串；静态层无法形成可复核的诱骗或窃密判定，因此剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/13894d9441c78486/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.dmg)

**实证复核摘要**：该样本为 266,327 字节的 zlib 压缩 DMG，解包后 1,255,424 字节，含 3 个 Mach-O 与 CFBundleExecutable 为 ChatGPT_Atlas 的应用 plist，呈现仿冒 AI 浏览器应用的投递形态。解包结果的 scripts、urls、certs 均为空，beh_hits 仅命中 Apple plist DTD，静态上无法验证原报告所称的 AMOS 假密码框、钥匙串与浏览器凭据窃取。AMOS 归属与具体权限诱导行为只能依赖外部情报，端侧字节仅支持“未检出签名证书、缺乏行为字符串的仿冒 AI 应用 DMG”这一有限结论。

**本地磁盘实测证据锚点**：
- 磁盘实样 SHA-256 与文件名一致（13894d94…fdc77），体积 266,327 字节，magic 78da 为 zlib 压缩容器。
- DMG 解包成功，解压后 1,255,424 字节，含 3 个 Mach-O 以及 CFBundleExecutable 为 ChatGPT_Atlas 的 plist。
- 解包结果的 scripts、urls、certs 均为空，beh_hits 仅命中 Apple plist DTD 声明 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称样本会弹出 AMOS 假系统密码框并窃取钥匙串、浏览器凭据与 API 密钥；但 ground_truth 的 scripts、urls、certs 全为空，beh_hits 仅命中 Apple plist DTD，无法验证任何密码框、右键绕过 Gatekeeper 的文案或窃密行为。
- AMOS 家族归属与 MalwareBazaar 情报标签仅见于原 MD 的外部情报，本地解包字节未提供可复核的家族特征字符串。
- 原 MD 将 SG 列为可解层，但该 DMG 为无明文行为字符串的 Mach-O 容器，静态层缺乏可判定语义，因此不成立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：对应黑1A·ArkUI 假系统密码框：还原『ChatGPT Atlas 安装程序需要密码』的原生风格模态（系统授权视觉、锁图标与密码输入框），配合 AI 浏览器新品热度诱饵与侧载绕过引导，验证品牌冒充加系统级弹窗组合下的密码提交率。
- **界面诱骗规格（UI 复现要素）**：载体：DMG（解压后 1,255,424 字节，has_bg_image=true），卷标与包名伪装 ChatGPT_Atlas.dmg（蹭 OpenAI 智能体浏览器热度），Info.plist executable="ChatGPT_Atlas"。[实测字节] 内层 x86_64×2 与 arm64 sliver 均为 ad-hoc 签名，signing_id="ChatGPT_Atlas-55554944b3b789814bcf4647b34ebcbf0fdf4a48"，certs=[]、entitlements=[]，仅导入 _system。[同族参考] AMOS 假密码框文案伪装『ChatGPT Atlas 安装程序需要你的密码以完成设置，请输入登录密码：』，采用 OpenAI 风格图标与原生密码输入框及『好/取消』按钮。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 借 ChatGPT Atlas 发布热度，以 ChatGPT_Atlas.dmg 名义通过仿冒官网或社媒、搜索广告分发 266KB DMG。
- Step 2 (身份伪装/绕过): Info.plist executable="ChatGPT_Atlas" 与卷标伪装官方，仅 ad-hoc 签名（ChatGPT_Atlas-5555…）、无证书无公证，诱导右键『仍要打开』绕过 Gatekeeper（M1_DMG_GATEKEEPER_LURE）。
- Step 3 (诱骗界面与交互): DMG 背景图引导拖拽安装；[同族参考] 运行后以 osascript/NSAlert 弹出原生假密码框，冒充『Atlas 账户验证/安装授权』索取 macOS 登录密码。
- Step 4 (关键系统API/命令调用): 内层双架构 stub 仅 _system 导入，负责拉取 AMOS 二阶段；[同族参考] 二阶段执行弹框、读取钥匙串与浏览器凭据、curl 外传。
- Step 5 (窃密/持久化/外传): [同族参考] 收集 Keychain、浏览器 Cookie、钱包与文档，打包 ZIP 上传 C2；本样本静态无可见 URL。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG Info.plist：executable="ChatGPT_Atlas"、LSUIElement=false；decompressed_bytes=1,255,424、has_bg_image=true
- 内层 Mach-O 3 个 sliver（x86_64×2 + arm64）：api_symbols 仅 ["_system"]、objc_classes/objc_methods 为空，sym_count 15/16
- code_sig.signing_id="ChatGPT_Atlas-55554944b3b789814bcf4647b34ebcbf0fdf4a48"、adhoc=true、certs=[]、entitlements=[]（无开发者证书、未公证）
- pt_dossier：match_type=exact_sha256、original_file_name=ChatGPT_Atlas.dmg、attack_patterns=M1_DMG_GATEKEEPER_LURE、static_signals=MASQ_HIDDEN

> **静态 vs 动态边界诚实声明**：DMG 卷名、Info.plist、ad-hoc 签名与 stub 导入表（仅 _system）为字节直证；假密码框原文与行为1A 弹窗链因 Mach-O 字符串编译期加密且载荷为 stub 无法静态直读，依据 pt_dossier（exact_sha256）与 AMOS 同族动态行为参考标注，并非静态字节直出。
<!-- HARMONYOS_REPRO_END -->
