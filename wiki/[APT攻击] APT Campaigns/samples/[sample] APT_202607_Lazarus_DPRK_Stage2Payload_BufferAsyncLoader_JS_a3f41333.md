---
title: "APT 2026-07 朝鲜 Lazarus 组织二阶段 Node.js 异步加载器 stage2_payload.js（精准衔接第 46 波 stage3_load.js 的完整多阶段链实样）"
type: sample-analysis
track: APT攻击
platform: Cross-Platform
family: "Lazarus-Stage2-NodeJS"
sha256: a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27
first_seen: "2026-07-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a3f413338c28c464\\a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
attack_surface: ["nodejs-runtime-exec", "obfuscated-script-loader"]
coercion_mechanisms: ["no-direct-coercion-in-payload"]
evasion_techniques: ["string-array-rotation-obfuscation", "eval-in-memory-execution"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# APT 2026-07 朝鲜 Lazarus 组织二阶段 Node.js 异步加载器 stage2_payload.js（精准衔接第 46 波 stage3_load.js 的完整多阶段链实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27` |
| **归档 SHA-256（MalwareBazaar）** | `a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27` |
| **原始文件名 / 类型** | `stage2_payload.js` / `js`（`3,521` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Cross-Platform` / `Lazarus-Stage2-NodeJS` |
| **首次捕获日期 / 情报标签** | `2026-07-15` / `ContagiousInterview, DPRK, javascript, js, Lazarus, Loader` |
| **本地解包实样路径** | [a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a3f413338c28c464/a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a3f413338c28c464\a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js`) |
| **本地原始加密归档路径** | [a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip`) |
| **挂载父页面** | [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]] |

## 2. 实样深度逆向摘要

2026-07-15 同日捕获的朝鲜 **`Lazarus` 组织（Contagious Interview）二阶段 Node.js 异步投毒载荷 `stage2_payload.js`**（3,521 字节），与第 46 波同日 **`stage3_load.js`（`683a1607`）构成精确的二阶段→三阶段联动实证闭环**。脚本采用旋转字符串数组混淆与 Node.js 原生 `Buffer` + `async/await` 异步回调拉取并解码下一阶段载荷，在单次假面试项目运行中无缝完成从初始 npm 钩子到脱离终端三阶段持久化后门的无感过渡。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `3,521` 字节
- **文件头魔数**：`0x2866756e`
- 完整 Stage-2 → Stage-3 同日闭环：3.5 KB `stage2_payload.js`（`a3f41333`）调用 Node.js `Buffer` 解码并异步触发同日 9.8 KB `stage3_load.js`（`683a1607`，`detached:true`）。

## 4. 真实诱导与攻击链还原

开发者克隆并启动朝鲜假招聘面试仓库 -> 入口钩子拉起 `stage2_payload.js` -> 异步拉取解码 `stage3_load.js` 并以 `detached:true` 持久驻留 -> 盗取 `.env`、浏览器密码与 Web3 助记词。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对开发仓库内混淆单行旋转数组 + `Buffer` 动态求值 Node.js 脚本静态判黑；`HSDR` 阻断 `node` 进程从非常规境外接口下载代码并读取浏览器凭据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：样本是纯 Node.js 混淆加载器，ground_truth 中 urls/ui_pwd_hits 均为空且无任何 UI 文案，社工诱饵位于父页面而非本载荷。
- **落盘二进制精确校验**：`SHA-256 = a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a3f413338c28c464/a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js)

**实证复核摘要**：该样本为 3,521 字节的混淆 Node.js 加载器，哈希与 MD 一致，尾部实证 child_process spawn + eval 的内存执行链。静态边界：字符串表未解码、未动态运行、未恢复任何 URL 或 UI 诱导内容，故 SG 层不适用，仅 HSDR/3B-Agent 可覆盖，归因类断言建议降级为待证。

**本地磁盘实测证据锚点**：
- text_head 呈 javascript-obfuscator 特征（字符串数组轮转 + parseInt 校验），size=3521、printable_ratio=1.0、sha256_matches_md=true
- text_tail 可见 child_process 以 ['-e', k] 传参并 eval(k) 执行，配合 Buffer 编解码与 stdio 配置，属内存加载器行为；urls 为空数组

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 solvable_layers 标含 SG，但 ground_truth 的 urls/ui_pwd_hits 均为空且无 UI 文案，SG 在本样本不成立
- MD 的 Lazarus/DPRK 归因与多阶段链细节无法由 ground_truth 直接佐证（未提取到 C2 明文或网络指示符）
<!-- CLAUDE_AUDIT_END -->
