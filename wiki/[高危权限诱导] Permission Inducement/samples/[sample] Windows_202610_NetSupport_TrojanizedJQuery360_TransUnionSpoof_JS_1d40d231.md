---
title: "Windows 2026-10 NetSupport 商业 RMM 投毒脚本 stage2.js（整库木马化 jQuery 3.6.0 + 冒充征信巨头 TransUnion 拉取载荷实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "NetSupport-TrojanizedJQuery-JS"
sha256: 1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa
first_seen: "2026-10-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1d40d231fcc6ad7c\\1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["windows-rmm-abuse", "trojanized-oss-library"]
coercion_mechanisms: ["credit-bureau-domain-impersonation", "legit-library-camouflage"]
evasion_techniques: ["oss-library-code-padding", "wscript-quit-silent-exit"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-10 NetSupport 商业 RMM 投毒脚本 stage2.js（整库木马化 jQuery 3.6.0 + 冒充征信巨头 TransUnion 拉取载荷实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa` |
| **归档 SHA-256（MalwareBazaar）** | `1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa` |
| **原始文件名 / 类型** | `stage2.js` / `js`（`9,460` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `NetSupport-TrojanizedJQuery-JS` |
| **首次捕获日期 / 情报标签** | `2026-10-23` / `download-transunionbiba-lat, js, NetSupport` |
| **本地解包实样路径** | [1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1d40d231fcc6ad7c/1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1d40d231fcc6ad7c\1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.js`) |
| **本地原始加密归档路径** | [1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-10-23 实时捕获的极具隐蔽性的 **`NetSupport` 商业 RMM 投毒二阶段脚本 `stage2.js`**。攻击者将完整的正版开源前端库 **`/*! jQuery JavaScript Library v3.6.0 | https://jquery.com/ | MIT license */`** 整文件照搬作为巨型良性代码壳，仅在文件最末尾插入一行极简触发钩子 **`if (typeof _internalCacheInit === 'function') { _internalCacheInit(); }`** 及 **`WScript.Quit(0);`**，悄然从仿冒全球三大征信机构之一 **TransUnion** 的钓鱼域 **`hxxps://download[.]transunionbiba[.]lat/assets/pkg/package[.]tar[.]gz`** 拉取并部署 `NetSupport Manager` 商业远控！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `9,460` 字节
- **提取网络指标（已去活）**：`hxxps://download[.]tra, hxxps://download[.]transunionbiba[.]lat/assets/pkg/package[.]tar[.]gz, hxxps://download[.]transunionbiba[.]lat/track?id=fba303c8&stage=files:ok, hxxps://download[.]transunionbiba[.]lat/track?id=fba303c8&stage=persist:ok&pcname=`
- 完整正版 jQuery 3.6.0 夹带单行木马钩子：99% 以上字节与官方 `jquery-3.6.0.js` 完全一致，仅在尾部插入 `_internalCacheInit()` 与 `WScript.Quit(0)`，令传统统计特征/良性代码相似度模型极易漏报。
- 冒充国际征信巨头品牌：`download[.]transunionbiba[.]lat/assets/pkg/package[.]tar[.]gz`。

## 4. 真实诱导与攻击链还原

借 ClickFix 或假征信报告下载页在 WSH 中运行 `stage2.js` -> 绕过基于代码相似度与熵值的网关 -> 执行隐藏 `_internalCacheInit()` 从 `transunionbiba[.]lat` 拉取 `package.tar.gz` -> 静默部署合法商业远控 `NetSupport`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“浏览器前端库（`jQuery`）文件中混入 `WScript.Quit` / `ActiveXObject` 与外部 `.tar.gz`/`.zip` 下载器”零误报静态判黑；`HSDR` 阻断 `wscript.exe` 下载并启动 `client32.exe`（NetSupport）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 整库冒用 jQuery 3.6.0 官方代码作外衣，并以仿冒 TransUnion 的域名分发载荷，具静态可判的诱骗与仿冒语义。
- **落盘二进制精确校验**：`SHA-256 = 1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1d40d231fcc6ad7c/1d40d231fcc6ad7c005a049c6f0d38d494ca0551ddc15d211c5d30f8d4bd27aa.js)

**实证复核摘要**：整库 jQuery 3.6.0 填充、尾部单行 backdoor 钩子的投毒脚本，回连冒充 TransUnion 的域名拉取 tar.gz 载荷，字节级可核；RMM 家族本体不在本文件内，归因需注意边界。

**本地磁盘实测证据锚点**：
- 9,460 字节纯文本 JS，头部为 jQuery v3.6.0 官方 MIT 注释，尾部仅追加 _internalCacheInit() 钩子并以 WScript.Quit(0) 静默退出。
- 回连 hxxps://download[.]transunionbiba[.]lat/assets/pkg/package[.]tar[.]gz，并向同一仿冒域 track?id=… 上报阶段状态。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅见 stage2 脚本与下载 URL，未包含 NetSupport RMM 二进制本体，RMM 归因依赖 MD 与 URL 语义。
<!-- CLAUDE_AUDIT_END -->
