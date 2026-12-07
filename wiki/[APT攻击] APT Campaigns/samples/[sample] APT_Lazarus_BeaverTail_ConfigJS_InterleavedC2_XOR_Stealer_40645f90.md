---
title: "朝鲜 Lazarus BeaverTail config.js（6KB 纯 Node.js 10 字节交织切片 C2 与 slice(1) 异或窃密实样）"
type: sample_analysis
track: APT攻击
platform: Cross-Platform
family: "BeaverTail (Lazarus)"
sha256: 40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797
archive_sha256: "48934e0a9365ebc80f447c5b45760f5bcad9e3ea47e1032462b9acbb564713dd"
first_seen: "2023-12-22"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\40645f9052e03fed\\config.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797.zip"
attack_surface: ["nodejs_supply_chain_module", "browser_wallet_credential_stealer"]
coercion_mechanisms: ["fake_web3_coding_test_lure"]
evasion_techniques: ["slice1_prefix_base64", "rotating_4byte_xor_string_table"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 朝鲜 Lazarus BeaverTail config.js（6KB 纯 Node.js 10 字节交织切片 C2 与 slice(1) 异或窃密实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797` |
| **原始交付文件名 / 归档** | `config.js` |
| **归属家族 / 赛道** | `BeaverTail (Lazarus)` / **APT攻击**（`Cross-Platform`） |
| **首次捕获 / 归档日期** | `2023-12-22`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `6,504` 字节 |
| **本地落盘路径（永久留存）** | [config.js](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/40645f9052e03fed/config.js) |
| **本地归档路径** | [40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797.zip) |
| **父级事件档案** | [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |

## 2. 核心发现摘要

朝鲜 Lazarus 关联组织 **`BeaverTail`** 独立投放模块 `config.js`（6 KB，与同日 `sandwich_bot` 归档 `104926c2` 同源）。整段载荷仅靠纯 Node.js 原生接口运行，采用**三层轻量级字符串隐匿**：（1）去首字符 `slice(1)` 的 Base64 还原核心 API 名（`2Y2hhckNvZGVBdA` -> `charCodeAt`、`zcGF0aA` -> `path`）；（2）4 字节固定密钥 `"utf8"` 循环异或还原 `require()` 与 `os` 主机画像函数；（3）将主 C2 URL 切分为 4 组 10 字符片段交织塞入 `"MTQ0LjE3MiaHR0cDovLw43NC40ODoxMjI0      "`，运行期重组解码直指 **`hxxp://144[.]172[.]74[.]48:1224`**。

## 3. 逆向与静态结构实证

- 10 字节交织切片 C2 解码实证：函数 `X` 遍历 `s=0..9` 同步抽取原串 `[0..9]`、`[10..19]`、`[20..29]`、`[30..39]` 并分别前置 `'b'` 与 `'a'` 还原为 `r('aHR0cDovLw') + r('MTQ0LjE3Mi43NC40ODoxMjI0')` -> **`hxxp://144[.]172[.]74[.]48:1224`**（Lazarus 标志性 `:1224` 端口）。
- 无第三方恶意依赖：借动态异或函数 `E(t)` 与 `require()` 延迟加载 `os`、`fs`、`path` 与 HTTP 请求模块，使 `package.json` 依赖树表面完全合规。
- 全平台通用窃密：通过 `os.platform()`、`os.homedir()` 自动适配 macOS、Windows 与 Linux，窃取全量 Chrome/Brave/Opera 扩展钱包与本地登录凭据并拉取二阶段 InvisibleFerret。

## 4. 完整诱导与攻击链还原

以看似普通配置文件 `config.js` 藏匿于 Web3 面试题或开源项目 -> 开发者启动项目自动 `require('./config')` -> 动态异或与交织解密还原 `144[.]172[.]74[.]48:1224` -> 横扫本机浏览器钱包扩展、Keychain/Login Data 与环境密钥。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Supply-Chain-NodeJS-Backdoor`, `Developer-Interview-Lure`, `Cross-OS-Browser-Wallet-Stealer`
- **诱导心理机制**：`fake-web3-coding-test-config-import`
- **对抗逃逸特征**：`10-char-interleaved-base64-c2`, `4byte-utf8-key-xor-string-table`, `slice1-prefix-stripped-base64`, `dynamic-require-os-fs-path`
- **分层落地判定**：`SG` 针对 `.js` 文件中出现 `slice(1)` + `Buffer.from(..., 'base64')` + 4 字节 XOR 循环 + `:1224` 端口解码逻辑建立 BeaverTail 专属零误报规则；`HSDR` 在 `node` 进程读取浏览器扩展钱包目录并直连裸 IP 1224 端口时即时阻断；`3B-Agent` 关联开发者代码库导入越界行为判定朝鲜 APT 供应链投毒。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：该样本是纯 Node.js 模块，没有 UI 表面；cvv、bank 仅为代码字符串，has_pwd_input=false
- **落盘二进制精确校验**：`SHA-256 = 40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/40645f9052e03fed/config.js)

**实证复核摘要**：BeaverTail 纯 Node.js 窃密模块，双向字符串混淆与主目录遍历均已字节级验证；因无任何 UI 密码框，按严苛口径从密码框诱导改归 silent_infostealer_dropper 子轨，而非网页或弹窗类凭据钓鱼。

**本地磁盘实测证据锚点**：
- 全明文 config.js（6,504 字节，printable_ratio 1.0）：先 slice(1) 去前缀再做 base64 解码，并以 3&ii 轮转 4 字节密钥异或还原 require('charCodeAt'/'path'/'os') 字符串表
- 尾部逻辑遍历 ~/ 下目录批量落盘，以 6e5 ms（10 分钟）间隔最多重跑 5 次，全程无任何 UI 密码输入

**自查纠偏记录（较旧版报告修正项）**：
- urls 为空属预期行为：C2 地址由异或字符串表在运行时还原，静态清单中没有明文 URL
- MD 将 SG 列入可解层，但样本没有 UI 文本，建议改为 HSDR/3B-Agent
- 样本原按疑似密码框诱导收录（ui_pwd_hits 含 cvv/bank），实测 has_pwd_input=false，应改归后台窃密子轨（silent_infostealer_dropper）
<!-- CLAUDE_AUDIT_END -->
