---
title: "[sample] MacSync (seohumanoid_curl_loader.zsh / 4e2698b6) 2026-11 Base64+Gzip无文件远程拉取AppleScript弹假密码框与10MB分片外传逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MacSync"
platform: "macOS"
sha256: "4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a"
package: "seohumanoid_curl_loader.zsh"
parent_event: "../[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4e2698b617506245\\4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zsh"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip"
sample_on_disk: true
attack_surface: ["macos_fake_password_dialog", "macos_fileless_osascript_pipe", "macos_keychain_theft", "macos_browser_wallet_theft"]
coercion_mechanisms: ["clickfix_terminal_paste_delivery", "remote_dynamic_osascript_password_prompt"]
evasion_techniques: ["base64_gzip_heredoc_zsh_wrapper", "fileless_network_to_osascript_stdin", "stdio_detach_daemon_background", "10mb_chunked_put_exfiltration"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
