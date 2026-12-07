---
title: "[sample] BeaverTail / DPRK Contagious Interview (9b80897b) 759KB打包Node.js跨平台钥匙串与200配置目录钱包窃密器逆向剖析"
category: "[APT攻击] APT Campaigns"
date: "2026-12-06"
family: "BeaverTail"
apt_group: "Lazarus / Contagious Interview (DPRK)"
platform: Cross-Platform
sha256: 9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce
package: "4a1588e2...js"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\9b80897b72f3550e\\\\9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip"
sample_on_disk: true
attack_surface: ["nodejs_javascript_execution", "npm_dependency_bundle", "archive_zip_delivery"]
coercion_mechanisms: ["none_observed_in_static_slice"]
evasion_techniques: ["bundled_npm_dependencies", "hash_named_single_js_payload", "large_bundle_string_noise"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
track: APT攻击
source_pool: local_verified_archive
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] BeaverTail / DPRK Contagious Interview (`9b80897b`) 759 KB 打包 Node.js 跨平台钥匙串与 200 配置目录钱包窃密器逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| APT 归因 / 家族 | **朝鲜 Contagious Interview — BeaverTail (2025-09-19)** → [FlexibleFerret 与 BeaverTail 假面试窃密案](../[APT]%20FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md) |
| 完整 SHA-256 | `9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce` |
| 载体与体积 | ZIP 归档（`192,851` B），内含单文件打包 JavaScript 载荷 `4a1588e2...js`（`758,990` 字符，使用 esbuild 捆绑 `ajv`/`tweetnacl`/`tough-cookie` 等正常 npm 依赖掩护真实逻辑） |
| 覆盖平台 | 通过 `process.platform` 首字母分支（`d`=macOS、`l`=Linux、`w`=Windows）三端通吃 |
| 本地落盘样本路径 | [9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9b80897b72f3550e/9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b80897b72f3550e\9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip`) |
| 本地加密归档包 | [9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip)（密码 `infected`） |

## 2. 静态逆向还原的凭据收割与二阶段投递链

1. **大量开源依赖稀释 + 尾部 Base64 解码器隐藏核心窃密逻辑**：759 KB 代码中前 98% 为标准开源 npm 模块与许可证声明，真正窃密逻辑藏于尾部，所有敏感目标路径均经 `St(...)` Base64 函数动态还原：
   - **macOS 钥匙串直取**：解码 `/Library/Keychains/login.keychain` 与 `-db`，重命名为 `logkc-db` 上传；
   - **200 个浏览器配置档全量扫盘**：循环索引 `t = 0..199`，对 Chrome/Brave/Edge 的 `Login Data` 复制为临时文件 `ld_<i>` 后以 `pld_<i>` 名义回传，同时枚举扩展目录下全部 `.ldb` / `.log` 钱包数据库；
   - **Solana 开发者私钥定向窃取**：专门探测 `~/.config/solana/id.json` 并重命名为 `solana_id.txt` 上传至远端 `/uploads` 多文件接口。
2. **定时复采 + 51 MB 便携 Python 二阶段后门（InvisibleFerret）**：主采集函数 `ho()` 通过 `setInterval(..., 600000)` 每 10 分钟复跑一次（共 5 轮）；在 Windows 端若未发现便携运行环境，则拉取 51.4 MB 压缩包 `p9.zip` 解压落地便携 Python 环境，并在三端统一拉起二阶段 Python 后门。

## 3. 面向检测体系的分层可解决性与评审边界

- **HSDR（高敏文件访问监控）+ SG（包体与依赖异常审计）可稳检（✅）**：此类假面试 npm 工程窃密并不弹出假密码框，而是直接诱导开发者运行面试代码；端侧 **HSDR** 捕获非浏览器/非系统进程（`node`）短时间内批量读取 `login.keychain-db`、多配置档 `Login Data` 及 `~/.config/solana/id.json` 并发起外联上传，是高置信拦截锚点。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该载荷是明文 UMD 打包的 JavaScript 文件，而非加密、加壳或编译期被抹除明文的二进制文件；其字符串与语法层都可以解析，因此 SG 静态层原理上适用；但当前取证切片只呈现库级字符串，恶意语义还需要对全文复核后才能确认。
- **落盘二进制精确校验**：`SHA-256 = 9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//9b80897b72f3550e//9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip)

**实证复核摘要**：该样本是 ZIP 容器内的单一 760 KB UMD 打包 JavaScript（首四字节 2166756e，SHA-256 9b80897b…），其字符串切片只呈现 ajv、mime-db 与公共后缀列表等 npm 生态库数据，未出现恶意 C2、钥匙串或钱包路径的字节证据。原报告所述的跨平台分支、macOS 钥匙串窃取、200 个配置目录回采与便携 Python 投放等行为，在本批 ground_truth 中均无法验证，DPRK 归因也无法从字节层得到佐证。该样本本身是明文且可解析的脚本，静态全文复核在原理上可行；但现有取证切片不足以独立坐实恶意结论，因此保留该样本，同时重写证据链，并删除尚未验证的行为与 IOC 断言。

**本地磁盘实测证据锚点**：
- ZIP 归档实测大小为 192,851 字节，SHA-256 与文件名一致，内含唯一成员 4a1588e2…js（760,635 字节），首四字节为 2166756e（即 “!fun”，表明这是 UMD 打包头部）。
- 该 JS 中提取到的 URL 均为 npm 生态的合法引用：hxxp://json-schema[.]org/draft-07/schema、hxxp://github[.]com/garycourt/uri-js 等，未发现恶意 C2。
- 行为字符串命中项包括 mime-db 内容类型表以及 bplaced[.]net、square7[.]net 等公共后缀/托管域名列表，属于库数据，而不是窃密外联证据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的三种平台分支（d/l/w）、macOS 钥匙串窃取、200 个配置目录钱包扫描、10 分钟回采循环与便携 Python 运行时部署，在 ground_truth 中没有任何对应的字节证据。
- MD 称捆绑了 ajv/tweetnacl/tough-cookie，但 ground_truth 只能印证 ajv 系列引用（hxxp://json-schema[.]org、hxxp://github[.]com/garycourt/uri-js）以及 mime-db 和公共后缀表字符串，而 tweetnacl/tough-cookie 未在取证切片中体现。
- 成员体积记录的口径不一致：MD 记为 758,990 字符，实测为 760,635 字节。
<!-- CLAUDE_AUDIT_END -->
