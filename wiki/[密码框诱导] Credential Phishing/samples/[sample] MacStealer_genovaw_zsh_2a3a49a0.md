---
title: "[sample] MacStealer (genovaw.com / 2a3a49a0) 2026-09 与MacSync同源MaaS脚本框架实证（远程dynamic管道osascript+osalogging.zip）"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MacStealer"
platform: "macOS"
sha256: "2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93"
package: "genovaw_loader.sh"
parent_event: "../[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a3a49a04d3addb4\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip"
sample_on_disk: true
attack_surface: ["macos_fake_password_dialog", "macos_fileless_osascript_pipe", "macos_keychain_theft"]
coercion_mechanisms: ["clickfix_terminal_paste_delivery", "remote_dynamic_osascript_password_prompt"]
evasion_techniques: ["base64_gzip_heredoc_zsh_wrapper", "shared_maas_dropper_template", "fileless_network_to_osascript_stdin", "10mb_chunked_put_exfiltration"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
