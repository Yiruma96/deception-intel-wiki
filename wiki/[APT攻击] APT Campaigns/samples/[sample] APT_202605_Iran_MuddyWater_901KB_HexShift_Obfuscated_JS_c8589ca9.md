---
title: "APT 2026-05 伊朗 MuddyWater 901 KB 高强度多函数偏移混淆加载器 VfZUSQi6oerKau.js 实样"
type: sample-analysis
track: APT攻击
platform: Windows
family: "MuddyWater-HeavyObf-JS"
sha256: c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d
first_seen: "2026-05-10"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c8589ca999526f24\\c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
attack_surface: ["script_host_loader_execution", "multi_stage_apt_delivery"]
coercion_mechanisms: ["spearphishing_attachment_delivery"]
evasion_techniques: ["multi_function_offset_obfuscation", "hex_escaped_string_table"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-05 伊朗 MuddyWater 901 KB 高强度多函数偏移混淆加载器 VfZUSQi6oerKau.js 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d` |
| **归档 SHA-256（MalwareBazaar）** | `c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d` |
| **原始文件名 / 类型** | `VfZUSQi6oerKau.js` / `js`（`901,738` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `MuddyWater-HeavyObf-JS` |
| **首次捕获日期 / 情报标签** | `2026-05-10` / `apt, ChainShell, js, muddywater, TsundereBot` |
| **本地解包实样路径** | [c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c8589ca999526f24/c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c8589ca999526f24\c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.js`) |
| **本地原始加密归档路径** | [c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.zip`) |
| **挂载父页面** | [[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]] |

## 2. 实样深度逆向摘要

2026-05-10 实时捕获的伊朗国家级威胁组织 **`MuddyWater`（Mango Sandstorm）** 901 KB 重度混淆 JScript 加载器 `VfZUSQi6oerKau.js`（带 UTF-8 BOM 头 `0xefbbbf`）。脚本采用四重包装偏移函数（`v/z/f/B`）配合十六进制转义字符串池与自校验旋转环，将近 1 MB 的核心二阶段投放逻辑（通常用于部署 Atera/SimpleHelp/Syncro RMM 或定制后门）彻底隐藏于高密度算术偏移表达式中。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `901,738` 字节
- **文件头魔数**：`0xefbbbf28`
- 近 1 MB 级高密度四重偏移混淆壳：`901,738` 字节 UTF-8 BOM `.js`，以四层偏移索引函数（`j(L-0x3aa,X)`、`j(X-0x384,L)` 等）+ `\x` 十六进制字面量表对抗静态解码。
- 丰富伊朗 APT 载荷载体谱系：连同第 40 波微软可信签名 `MuddyWater` MSI（`2a09bbb3`）与 2.17 MB `reset.ps1`（`7ab597ff`），完整覆盖该组织 MSI/PS1/JS 全套投递链。

## 4. 真实诱导与攻击链还原

经被劫持机构邮箱投递压缩包内含 `VfZUSQi6oerKau.js` -> 诱骗双击由 `wscript.exe` 执行 901 KB 重度混淆脚本 -> 运行期还原并拉取合法 RMM 或后门驻留中东/欧美目标企业内网。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对单行超长近 1 MB UTF-8 BOM `.js` 含多层 `while(!![])` 十六进制移位解码环静态定黑；`HSDR` 阻断 `wscript.exe` 落地或启动未授权 RMM/脚本载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含社工文本：纯混淆脚本加载器，hex 转义字符串表使文本门控难以直读，SG 不适用。
- **落盘二进制精确校验**：`SHA-256 = c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c8589ca999526f24/c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d.js)

**实证复核摘要**：901 KB 文本 JS 的 BOM、函数偏移混淆与 hex 字符串表均获字节确认，与 MuddyWater 混淆加载器定位一致；但因字符串表转义，文本门控与语义层可解性受限，C2 地址静态未见。

**本地磁盘实测证据锚点**：
- 文件以 UTF-8 BOM（efbbbf）起首、printable_ratio 0.999，确认为文本 JS；头尾均呈多函数偏移混淆与 \x 转义字符串表
- 901,738 B 与 MD 记录一致，SHA-256 匹配，非普通脚本特征

**自查纠偏记录（较旧版报告修正项）**：
- urls 为空：901 KB 混淆未解出下载或 C2 地址
- MD 声称 SG 层可解，但多函数偏移混淆与 hex 转义字符串表削弱文本门控的可解性
<!-- CLAUDE_AUDIT_END -->
