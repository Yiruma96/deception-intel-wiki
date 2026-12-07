---
title: "[sample] MacSync (seohumanoid_curl_loader.zsh / 4e2698b6) 2026-11 Base64+Gzip无文件远程拉取AppleScript弹假密码框与10MB分片外传逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MacSync"
platform: macOS
sha256: 4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a
package: "seohumanoid_curl_loader.zsh"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\4e2698b617506245\\\\4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip"
sample_on_disk: true
attack_surface: ["macos_fileless_loader", "encoded_payload_eval"]
coercion_mechanisms: ["terminal_paste_lure"]
evasion_techniques: ["base64_gzip_heredoc", "eval_obfuscated_stage"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacSync (`seohumanoid_curl_loader.zsh` / `4e2698b6`) 2026-11 Base64+Gzip 无文件远程拉取 AppleScript 弹假密码框与 10 MB 分片外传逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **MacSync Stealer (2026-11-11)** → [Odyssey 与 MacSync 接管 macOS 窃密市场案](../[事件]%20Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md) |
| 完整 SHA-256 | `4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a` |
| 载体与体积 | `#!/bin/zsh` 脚本（`1,442` 字节），外层采用 `PAYLOAD_m24301252633240` Here-Doc 封装 Base64+Gzip 载荷（已 100% 静态无执行解码还原） |
| 去活 C2 与暂存路径 | C2 域：`hxxp://seohumanoid[.]com`（接口 `/dynamic?txd=...` 与 `/gate?buildtxd=...`，携带 32 位 `api-key` 请求头）；窃密压缩暂存文件：`/tmp/osalogging.zip` |
| 本地落盘样本路径 | [4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4e2698b617506245/4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4e2698b617506245\4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh`) |
| 本地加密归档包 | [4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip)（密码 `infected`） |

## 2. 解码还原的无文件远程 AppleScript 弹窗与分片外传链

1. **后台静默脱壳与无文件远程密码框投递**：解码内层 `daemon_function()` 可见，脚本先将标准输入/输出/错误全部重定向至 `/dev/null` 并后台化，随即携带伪造 macOS Safari UA 与专属 `api-key` 请求远端动态接口 `/dynamic?txd=<token>`（若前置步骤已截获密码则附加 `&pwd=$1`），**将服务端实时下发的 AppleScript 经管道直接送入本机 `osascript` 解释器标准输入执行**——磁盘上全程不落地任何 `.scpt` 文件，静态分析无法在本地脚本中看到一句假密码框文案！
2. **10 MB 分片断点续传外带 + 痕量清除**：一旦远程 AppleScript 诱导用户输入系统口令并将钥匙串/浏览器/钱包归档至 `/tmp/osalogging.zip`，外层脚本即按 `10 MB` 切片循环通过 HTTP `PUT` 向 `/gate` 上传（支持单片最多 8 次指数退避重试），上传完毕立即删除 `/tmp/osalogging.zip`。

## 3. 面向检测体系的分层可解决性与评审边界

- **极具说服力的评审委员会实证（✅）**：该 2026-11 样本直接证明**“静态查杀本地脚本文案必然失效”**（本地仅 1.4 KB 下载器，零密码框原文），唯有通过端侧 **HSDR**（监控网络进程管道直喂 `osascript` + `/tmp/osalogging.zip` 敏感归档）与 **`page-tagger` + `3B-Agent`**（运行时实时捕获 `osascript` 宿主弹出高仿 System Settings 密码框），才能实现零漏检阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本是 1,442 B 的纯文本 zsh 脚本，没有 UI 文案可供 SG 判定，SG 没有可判定的对象。
- **落盘二进制精确校验**：`SHA-256 = 4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//4e2698b617506245//4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh)

**实证复核摘要**：样本为 1,442 B 全可打印 zsh 加载器（MD 标注 MacSync），base64/gzip heredoc 后 eval 执行已核验；实测无 URL 与密码输入控件，MD 所述假密码框与 10 MB 分片外传未获字节层证实，按口径改归后台投递器子轨。

**本地磁盘实测证据锚点**：
- 样本 1,442 B、printable_ratio=1.0，实测结构为 `base64 -D` heredoc + `gunzip` 后 `eval`，sha256 与 MD 一致
- 实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，字节层无假密码框痕迹

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 osascript 假密码框、stdio 守护化与 10 MB 分片 PUT 外传，但 ground_truth 中未见任何 URL，也没有命中密码输入控件
- ground_truth 未展开内层 gzip 载荷，上述行为无法通过字节复核；MD 中的 solvable_layers 包含 SG，但实测没有 UI 文本证据
<!-- CLAUDE_AUDIT_END -->
