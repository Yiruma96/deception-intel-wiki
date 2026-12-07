---
title: "[sample] MacStealer (genovaw.com / 2a3a49a0) 2026-09 与MacSync同源MaaS脚本框架实证（远程dynamic管道osascript+osalogging.zip）"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MacStealer"
platform: macOS
sha256: 2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93
package: "genovaw_loader.sh"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\2a3a49a04d3addb4\\\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip"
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
# [sample] MacStealer (`genovaw[.]com` / `2a3a49a0`) 2026-09 与 MacSync 同源 MaaS 脚本框架实证逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **MacStealer (2026-09-20)** → [MacStealer 假 System Preferences 密码框窃密案](../[事件]%20MacStealer借DMG载体弹出假System%20Preferences密码框窃取钥匙串回传Telegram.md) |
| 完整 SHA-256 | `2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93` |
| 载体与体积 | `#!/bin/zsh` Base64+Gzip Here-Doc（`1,470` 字节，标签 `PAYLOAD_m22914554612161`） |
| 去活 C2 与同源证据 | C2 域：`hxxp://genovaw[.]com`（与 2026-11 `MacSync 4e2698b6` 代码结构逐行一致，仅更换域名、`txd` 令牌与 64 位 `api-key`，共用 `/tmp/osalogging.zip` 与 10 MB `PUT /gate` 分片上传器） |
| 本地落盘样本路径 | [2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2a3a49a04d3addb4/2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a3a49a04d3addb4\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh`) |
| 本地加密归档包 | [2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip)（密码 `infected`） |

## 2. 跨家族共享 macOS MaaS 投递模板的架构验证

静态解码比对 `2a3a49a0`（2026-09 标注 MacStealer）与 `4e2698b6`（2026-11 标注 MacSync）发现，两者均采用完全一致的 `daemon_function()` 后台守护框架、完全相同的 `/dynamic?txd=...&pwd=$1` 远程 AppleScript 管道喂入 `osascript`、完全一致的 `/tmp/osalogging.zip` 暂存路径与 10 MB 切片上传协议。这印证 2026 年 macOS 密码框窃密生态已高度标准化为少数底层 MaaS 投递基础设施。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层高置信泛化拦截（✅）**：针对此类标准化 MaaS 投递架构，端侧无需逐个追堵域名黑名单——只要在 **HSDR** 捕获“无签名 Shell 进程网络流直入 `osascript`”并在 **`page-tagger` + `3B-Agent`** 拦截 `osascript` 弹出的假系统密码窗，即可一次性覆盖整个 MaaS 生态家族。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本是纯文本 zsh 加载器，既没有可读的 UI 文案，也没有页面资源，因此 SG 没有可判定的对象。
- **落盘二进制精确校验**：`SHA-256 = 2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//2a3a49a04d3addb4//2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh)

**实证复核摘要**：样本是可字节核验的 macOS zsh 无文件加载器，外层 base64/gzip+eval 结构明确；ground_truth 未展开内层载荷，MD 所述系统密码框与回传仍属行为边界外声称，按口径应归入 silent infostealer dropper 子轨。

**本地磁盘实测证据锚点**：
- 样本 1,470 B、printable_ratio=1.0，实测为 `base64 -D` 读取 heredoc 后 `gunzip` 并 `eval` 执行的 zsh 脚本，sha256 与 MD 一致
- 实测无外联 URL（urls=[]），也没有命中任何密码输入控件（ui_pwd_hits=[]、has_pwd_input=false）

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称远程 osascript 假密码框与 Telegram 回传，但 ground_truth 中 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，这些说法没有得到字节层证据的支持
- ground_truth 未展开内层 gzip 载荷，因此弹窗与回传行为处于静态行为边界之外
<!-- CLAUDE_AUDIT_END -->
