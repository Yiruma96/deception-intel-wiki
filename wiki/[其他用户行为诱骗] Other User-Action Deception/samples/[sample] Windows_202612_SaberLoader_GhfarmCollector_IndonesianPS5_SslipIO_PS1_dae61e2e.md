---
title: "Windows 2026-12 SaberLoader（首次入库家族）印尼语注释 ghfarm C2 代理（sslip.io 泛解析 + 脱离父进程隐藏重启实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "SaberLoader-Ghfarm-PS1"
sha256: dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dae61e2e60f3a103\\dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows PowerShell HTTP backdoor", "IP-literal sslip.io C2"]
coercion_mechanisms: ["hidden self-relaunch after execution"]
evasion_techniques: ["env-var self-detach hidden relaunch", "sslip.io wildcard-DNS IP masking"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-12 SaberLoader（首次入库家族）印尼语注释 ghfarm C2 代理（sslip.io 泛解析 + 脱离父进程隐藏重启实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69` |
| **归档 SHA-256（MalwareBazaar）** | `dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69` |
| **原始文件名 / 类型** | `dae61e2e60f3a103.ps1` / `ps1`（`8,777` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `SaberLoader-Ghfarm-PS1` |
| **首次捕获日期 / 情报标签** | `2026-12-05` / `ps1, SaberLoader` |
| **本地解包实样路径** | [dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dae61e2e60f3a103/dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dae61e2e60f3a103\dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.ps1`) |
| **本地原始加密归档路径** | [dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-05 实时捕获的 **全库首例 `SaberLoader`（自称 `ghfarm collector / Nova-loader`）** 8.7 KB 纯 PowerShell 5 远程执行后门（`dae61e2e`）。脚本留存印尼语开发注释 **`# hidup mandiri: relaunch tersembunyi lalu induk keluar`（“独立存活：隐藏重启后退出父进程”）**，借环境变量 `$env:G_DET` 实现无痕脱壳分离，并利用合法免费泛解析域名 **`hxxps://195[.]178[.]110[.]200[.]sslip[.]io`**（配合自定义 UA `ghfarm`）轮询拉取远程指令并 POST 回传执行结果至 `/c/out/Nova-loader`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `8,777` 字节
- **提取网络指标（已去活）**：`hxxps://195[.]178[.]110[.]200[.]sslip[.]io, hxxps://api[.]ipify[.]org?format=json`
- 完整 C2 配置与泛解析基础设施实证：`$rid = 'Nova-loader'`、`$host_ = 'hxxps://195[.]178[.]110[.]200[.]sslip[.]io'`、`$ua = 'Mozilla/5[.]0 (Windows NT 10[.]0; Win64; x64) ghfarm'`，同时调用 `api[.]ipify[.]org` 获取外网 IP。
- 脱离父进程防追查机制：检测 `$env:G_DET` 为空时自动生成随机后缀副本并隐藏窗口重启，切断初始诱饵进程树关联。

## 4. 真实诱导与攻击链还原

由钓鱼脚本/ClickFix 启动 `SaberLoader` -> 自动隐身重启脱离初始进程树 -> 借 `sslip[.]io` 伪 HTTPS 域名与 `ghfarm` UA 回连拉取命令 -> 在受害主机执行侦察、窃密与横向渗透。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 PowerShell 轮询 `*.sslip.io` 域名并附带 `$env:` 自重启脱壳与 POST 回传命令输出循环静态定黑；`HSDR` 拦截 PowerShell 访问 `sslip.io` 类 IP 映射泛解析域名执行远程指令。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 PowerShell 中直接可见 C2 URL、隐藏重启与命令外传逻辑，SG 可静态命中。
- **落盘二进制精确校验**：`SHA-256 = dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dae61e2e60f3a103/dae61e2e60f3a103fe043a2d533a28550c8ce0d80fcf185fac5b493241085f69.ps1)

**实证复核摘要**：该 PS1 为可远程下指令并回传执行输出的加载器/后门，具备脱离父进程隐藏重启与 sslip.io 泛解析 C2；明文可读、属深字节可核验，但样本本身不含任何诱导型 UI。

**本地磁盘实测证据锚点**：
- 样本为 8,777 字节明文 PowerShell（printable_ratio 0.999），SHA-256 与 MD 记录一致。
- 字节中实见 C2 `hxxps://195[.]178[.]110[.]200[.]sslip[.]io`，并以 `G_DET` 环境变量触发隐藏重启及命令输出回传。

**自查纠偏记录（较旧版报告修正项）**：
- 实样为纯加载器阶段，字节中无任何权限诱导 UI 或文案，归类依赖链上投递上下文。
<!-- CLAUDE_AUDIT_END -->
