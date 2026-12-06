---
title: "[sample] BeaverTail / DPRK Contagious Interview (9b80897b) 759KB打包Node.js跨平台钥匙串与200配置目录钱包窃密器逆向剖析"
category: "[APT攻击] APT Campaigns"
date: "2026-12-06"
family: "BeaverTail"
apt_group: "Lazarus / Contagious Interview (DPRK)"
platform: "macOS/Windows/Linux"
sha256: "9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce"
package: "4a1588e2...js"
parent_event: "../[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9b80897b72f3550e\\9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9b80897b72f3550e594975408677a5a5d6b0b626971e485ead3d85cc7a3530ce.zip"
sample_on_disk: true
attack_surface: ["macos_keychain_theft", "browser_login_data_theft", "crypto_wallet_extension_theft", "stage2_python_backdoor_drop"]
coercion_mechanisms: ["fake_tech_interview_npm_repo_lure", "cross_platform_js_execution"]
evasion_techniques: ["esbuild_759kb_node_bundle", "base64_encoded_sensitive_paths", "10min_periodic_reharvest_loop", "portable_python_runtime_deployment"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
