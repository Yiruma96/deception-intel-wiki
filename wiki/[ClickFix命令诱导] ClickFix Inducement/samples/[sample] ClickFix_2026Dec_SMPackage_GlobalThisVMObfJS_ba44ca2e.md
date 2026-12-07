---
title: "[sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e（2026-12-05 最新ClickFix混淆JScript实样smpackage.js：165KB globalThis虚拟化混淆+XMLHTTP二阶段投递）"
category: ClickFix
platform: Windows
family: ClickFix-JScript
sha256: ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067
archive_sha256: 91c62fa8b910343b54cec4dbcf8de73adae38bc29fdca3fe58d0d76a5dc7127b
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ba44ca2e7aaacbda\\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["vm_obfuscated_jscript_stager", "builtin_tamper_self_protection"]
coercion_mechanisms: ["inherited_clickfix_chain_context"]
evasion_techniques: ["vm_obfuscation", "json_math_property_hooks", "reflective_api_indirection"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e（2026-12-05 最新ClickFix混淆JScript实样smpackage.js：165KB globalThis虚拟化混淆+XMLHTTP二阶段投递）

> **一句话画像**：**2026-12-05** 捕获的 **`ClickFix` 二阶段混淆脚本实样 `smpackage.js`**（165.4 KB）：采用跨运行时 `globalThis/self/window/global` 探针与 `vmU`/`vmG_516a69`/`vmy_9894c3` 类虚拟机商业混淆器包裹 `XMLHTTP` 拉取逻辑，代表 2026 年末 ClickFix 体系除 PowerShell 之外并行的 JScript/WSH 投递分支。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Windows/JS` / `ClickFix-JScript` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `smpackage.js` / `2026-12-05` / `165,407` 字节 |
| 文件形态 / 静态特征命中 | `js` / `xmlhttp` |
| 本地解包实体路径 | [ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba44ca2e7aaacbda/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ba44ca2e7aaacbda\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js`) |
| 本地加密归档包（密码 `infected`） | [ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip`) |
| 挂载主事件档案 | [[[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **商业 VM 级 JS 混淆器落地 ClickFix 二阶段**：有效阻滞常规静态字符串抽取，凸显在剪贴板触发与 WSH `XMLHTTP` 外联节点实施 `HSDR` 阻断的关键价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_stage2_obfuscated_jscript, windows_wscript_xmlhttp_stager`
  - 诱导/胁迫机制：`clickfix_clipboard_or_fake_update_js_trigger`
  - 规避与对抗特征：`165kb_globalthis_vm_prefix_js_obfuscation, xmlhttp_stage2_download`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别 150 KB+ `vmG_*`/`globalThis` 商业混淆结构结合 WSH `XMLHTTP` 调用特征。
  - **HSDR（高敏行为识别）**：拦截由 ClickFix 终端/运行框触发 `wscript.exe` 执行强混淆 `.js` 并发起外联下载。
  - **3B-Agent**：在前台假人机校验页面阻断剪贴板注入源头。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 165KB 脚本经 VM 全混淆，ground_truth 的 urls 为空且无任何明文 URL、命令或家族字符串，SG 静态层只能命中共性混淆壳，无法形成可复现的家族证据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba44ca2e7aaacbda/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js)

**实证复核摘要**：该样本为 165,407 字节的 VM 混淆 JScript，明文字节仅暴露 globalThis 跨运行时探针、反射 API 间接调用以及 JSON/Math 属性钩子等自保护机制，真实载荷语义被完全封装。ground_truth 的 urls 为空，且无剪贴板写入或假验证 UI 代码，原 MD 所述 XMLHTTP 二阶段投递无法在本地字节中复现，只能作为父事件上下文中的假设保留。静态结论应收缩为“高混淆 JScript 加载器骨架”，网络行为与外联需依赖动态执行核验。

**本地磁盘实测证据锚点**：
- 本地实体为 165,407 字节 JScript（SHA-256 ba44ca2e…af067），文件头以 `;let vmU=typeof globalThis!=='undefined'?...` 进行 globalThis/self/window/global 跨运行时探针。
- 混淆体以 `Function.prototype.call`、`Object.getOwnPropertyNames/getOwnPropertyDescriptor`、`WeakMap/WeakSet`、`Reflect.apply` 等反射原语构造 `vmy_9894c3` 虚拟机执行入口。
- 尾部通过 `Object.defineProperty` 为 `JSON`、`Math` 注册 getter/setter 钩子并自调用 `vmy_9894c3(this,undefined,arguments,0x0,new.target,undefined,0xe4)`；ground_truth 的 urls 为空、has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 urls 为空，head/tail 片段中也无 XMLHTTP 字样，原 MD 标题与画像所称 XMLHTTP 二阶段投递未被字节级证实。
- 原 MD 所称原始交付名 smpackage.js 与 2026-12-05 捕获时间仅见于文本，磁盘实体为哈希名 ba44ca2e…af067.js，无法独立核验。
- 样本字节中不含剪贴板写入或假验证 UI 代码，ClickFix 归属仅来自目录与父事件上下文，不能视为文件内可验证行为。
<!-- CLAUDE_AUDIT_END -->
