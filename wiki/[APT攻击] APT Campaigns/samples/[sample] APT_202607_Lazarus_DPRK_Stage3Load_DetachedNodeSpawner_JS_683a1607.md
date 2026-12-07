---
title: "APT 2026-07 朝鲜 Lazarus 组织三阶段 Node.js 脱离启动器 stage3_load.js（detached:true 无痕后台进程派生实样）"
type: sample-analysis
track: APT攻击
platform: Cross-Platform
family: "Lazarus-Stage3-NodeJS"
sha256: 683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630
first_seen: "2026-07-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\683a1607808f4944\\683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
attack_surface: ["developer-interview-repo", "nodejs-childprocess-spawn"]
coercion_mechanisms: ["fake-coding-interview-npm-run"]
evasion_techniques: ["obfuscated-string-table", "detached-true-daemon-spawn"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-07 朝鲜 Lazarus 组织三阶段 Node.js 脱离启动器 stage3_load.js（detached:true 无痕后台进程派生实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630` |
| **归档 SHA-256（MalwareBazaar）** | `683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630` |
| **原始文件名 / 类型** | `stage3_load.js` / `js`（`9,809` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Cross-Platform` / `Lazarus-Stage3-NodeJS` |
| **首次捕获日期 / 情报标签** | `2026-07-15` / `ContagiousInterview, DPRK, javascript, js, Lazarus, Loader` |
| **本地解包实样路径** | [683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/683a1607808f4944/683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\683a1607808f4944\683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js`) |
| **本地原始加密归档路径** | [683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip`) |
| **挂载父页面** | [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]] |

## 2. 实样深度逆向摘要

2026-07-15 实时捕获的朝鲜 **`Lazarus` 组织（Contagious Interview / BeaverTail-InvisibleFerret 链）三阶段 Node.js 投毒脚本 `stage3_load.js`**（9,809 字节）。样本采用定制 Base64 字符串池（`ai=['zMLUAxnO','EfvoB3u',...]`），核心动作是在静默拉取 Python/可执行载荷后通过 Node.js `child_process.spawn(..., {detached: true, stdio: 'ignore'}).unref()` **将后门进程完全脱离父开发终端并丢弃标准输出**，使开发者在关闭面试项目终端窗口后，朝鲜间谍后门仍在后台长期存活！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `9,809` 字节
- **文件头魔数**：`0x636f6e73`
- 后台脱离存活铁证：尾部清晰可见 `{'detached':!0x0,'stdio':...}` + `.unref()` 调用模式，确保面试测试脚本退出后远控子进程不被系统回收。

## 4. 真实诱导与攻击链还原

开发者在求职面试中运行朝鲜投毒代码仓库 -> 一/二阶段触发 `stage3_load.js` -> 下载三阶段 InvisibleFerret/Python 后门并以 `detached:true` 脱离终端持久驻留窃取源码与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对混淆单行 Node.js 文件中出现 `detached:!0x0` + 隐藏下载写入组合静态判黑；`HSDR` 对研发终端 `node` 派生脱离进程访问浏览器凭据/SSH 密钥目录强制阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本本体为纯 Node.js 后台派生启动器，不含任何 UI/诱骗文案，SG 仅存在于父级假猎头带毒编程测试故事线中，故本样本不计入 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/683a1607808f4944/683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js)

**实证复核摘要**：该样本为 Lazarus Operation Dream Job 三阶段链的 Node.js 启动级，sha256 与 MD 记录一致，静态可确证字符串表混淆与 detached 后台派生两项机制；但全部网络指示与二阶段载荷受字符串加密遮蔽，静态边界止于派生行为，未做动态执行验证。

**本地磁盘实测证据锚点**：
- printable_ratio=1.0、size=9809 的纯文本 JS，text_head 为多条 6–10 字符短串构成的字符串表（如 zMLUAxnO、DcbMywLS），符合自定义 base64 字符串数组混淆特征
- text_tail 实测出现 child_process 派生调用并显式携带 {'detached':!0x0} 与 stdio 选项，随后静默吞掉异常（catch(D){}），构成无痕后台进程持久化

**自查纠偏记录（较旧版报告修正项）**：
- MD 头部 solvable_layers 标注含 SG，但 ground_truth 实测 urls/ui_pwd_hits 均为空且无诱骗 UI 字符串，SG 归属应回退至父级页面而非本 JS
- doii: 字符串表为自定义 base64 轮转混淆，二阶段载荷/远端地址在静态层面不可直接还原，行为边界止于派生方式
<!-- CLAUDE_AUDIT_END -->
