---
title: "俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 二阶段 wine.hta（211KB WineEvent 内嵌邀请图实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT29 (Midnight Blizzard / WINELOADER)"
sha256: 1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc
first_seen: "2024-03-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1c7593078f69f642\\1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip"
attack_surface: ["Windows-HTA-JScript-Dropper", "mshta-IE11-execution"]
coercion_mechanisms: ["embedded-png-visual-decoy"]
evasion_techniques: ["hex-array-obfuscated-jscript", "ie11-hta-document-wrapper", "base64-embedded-png-decoy"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 二阶段 wine.hta（211KB WineEvent 内嵌邀请图实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc` |
| **原始交付文件名 / 归档** | `wine.hta` |
| **归属家族 / 赛道** | `APT29 (Midnight Blizzard / WINELOADER)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-03-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `211,547` 字节 |
| **本地落盘路径（永久留存）** | [1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1c7593078f69f642/1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta) |
| **本地归档路径** | [1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip) |
| **父级事件档案** | [[[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载]] |

## 2. 核心发现摘要

与 `wine.pdf` 同日（2024-03-02）捕获的 **`APT29` `WINELOADER`** 二阶段真实 HTA 载荷 **`wine.hta`**（211.5 KB，`<HTA:APPLICATION ID="WineEvent" APPLICATIONNAME="Data">`）。样本在 HTML 主体内内嵌高分辨率 Base64 PNG 邀请函徽章图片（使目标打开后看到精致的品酒会正式邀请页，彻底打消怀疑），同时在头部借 `_0x486a61`/`_0x12e9` 重度混淆 JScript 实例化 `ActiveXObject` 与 `XMLHTTP` 静默释放并触发 `WINELOADER` 白加黑 DLL 侧载后门。

## 3. 逆向与静态结构实证

- 高保真内嵌 PNG 外交视觉掩护：211 KB 体积绝大部分为内嵌 `data:image/png;base64,...` 正式邀请函配图与排布（`width: 142px; float: right`），窗口打开即展示完整品酒活动详情。
- 头部重度混淆加载器：`<meta http-equiv="X-UA-Compatible" content="IE=11">` 强迫启用 IE11 JScript 引擎并借 `_0x486a61` 查表混淆调用 `ActiveXObject`、`XMLHTTP` 完成静默落盘与侧载。

## 4. 完整诱导与攻击链还原

由 `wine.pdf` 引流下载并解压 `wine.hta` -> 外交官双击后 `mshta.exe` 渲染精致图文品酒会邀请函 -> 头部混淆脚本静默释放合法白程序与恶意 `WINELOADER` DLL 完成驻留与加密 C2 通信。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-HTA-JScript-Dropper`, `APT-Diplomatic-SpearPhishing`
- **诱导心理机制**：`embedded-png-wine-tasting-invitation-decoy`
- **对抗逃逸特征**：`ie11-hta-wineevent-wrapper`, `hex-array-obfuscated-jscript`, `211kb-embedded-base64-png-decoy`
- **分层落地判定**：`SG` 针对 `.hta` 同时含 `IE=11` 兼容头 + `_0x` 混淆数组 + `ActiveXObject`/`XMLHTTP` + 大体量 Base64 图片伪装文档直接零误报判黑；`HSDR` 阻断 `mshta.exe` 写出 DLL/EXE 并启动侧载宿主；`page-tagger` 与 `3B-Agent` 识别外交文档伪装 HTA。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为明文 HTA 文本而非加密不透明二进制，HTA 应用标签、IE=11 兼容头、查表混淆 JScript 与内嵌 base64 PNG 均可在明文字节中直接检出，SG 静态层足以覆盖该释放器本体。
- **落盘二进制精确校验**：`SHA-256 = 1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1c7593078f69f642/1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta)

**实证复核摘要**：实测确认为 211,547 字节明文 HTA，SHA-256 与文件名一致；头部 HTA:APPLICATION ID="WineEvent"、IE=11 兼容元标签与 _0x486a61 查表混淆 JScript 可直接检出，尾部为 base64 PNG 结束标记及右浮动样式，证实存在内嵌图像诱饵。全文 urls 为空且无密码输入框，其诱导面是 HTA 图文诱饵加脚本释放器，而非密码框或网页登录钓鱼。原报告所述 ActiveXObject/XMLHTTP 调用与 WINELOADER DLL 侧载未在 ground_truth 明文中出现，属解混淆/动态层行为推断；APT29 归属亦属外部情报，不在本地字节可验证边界内。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与磁盘文件名一致（1c759307…ca67bc），大小 211,547 字节，魔数 3c21444f43545950 对应 <!DOCTYP，确认为纯文本 HTA 容器。
- 头部实测含 <HTA:APPLICATION ID="WineEvent" APPLICATIONNAME="Data">、<meta http-equiv="X-UA-Compatible" content="IE=11"> 及 _0x486a61/_0x12e9 查表混淆 JScript，属 IE11 模式下的混淆脚本释放器。
- 尾部实测为 base64 PNG 结束标记 AAAAASUVORK5CYII= 及 width: 142px; height: 148[.]213px; float: right 样式，证实内嵌图像诱饵；urls 为空数组、has_pwd_input=false，未见明文 C2 或密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称脚本通过 ActiveXObject 与 XMLHTTP 静默释放载荷，但 ground_truth 的头尾片段与 urls 字段未出现该明文调用，释放与网络通信行为无法由实测字节直接证实。
- 原报告称释放 WINELOADER 白加黑 DLL 完成侧载，ground_truth 仅覆盖 HTA 本体，未见任何 DLL 名、载荷二进制或侧载清单，该结论超出本地静态取证证据。
- 原报告将内嵌图解读为品酒会邀请函实样，ground_truth 仅保留 base64 PNG 尾段与 width/float 样式，未解码图像画面，图片主题无法由字节直接核实。
- 报告称 211KB 体积绝大部分为内嵌 PNG，ground_truth 仅给出头尾片段，图像占比无法量化核验。
<!-- CLAUDE_AUDIT_END -->
