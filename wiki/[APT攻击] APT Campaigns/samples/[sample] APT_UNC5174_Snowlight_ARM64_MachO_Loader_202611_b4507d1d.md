---
title: "UNC5174 Snowlight（2026-11 33KB ARM64 Mach-O macOS 极简原生 C2 加载器实样）"
type: sample_analysis
track: "APT攻击"
platform: "macOS"
family: "Snowlight (UNC5174)"
sha256: "b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66"
archive_sha256: "98752cb9099148e3a048575678732f52d8b1660753ba924756beda39f660c2fc"
first_seen: "2026-11-14"
source_pool: "local_malwarebazaar_mac"
parent_event: "[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b4507d1dbf431ac6\b4507d1dbf431ac6.bin"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip"
attack_surface: ["macOS-ARM64-APT-Loader", "macOS-Tmp-Staging-Execution"]
coercion_mechanisms: ["developer-server-initial-access-loader"]
evasion_techniques: ["arm64-native-33kb-minimal-loader", "raw-socket-custom-http-c2", "hidden-tmp-x1-unix-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# UNC5174 Snowlight（2026-11 33KB ARM64 Mach-O macOS 极简原生 C2 加载器实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66` |
| **原始交付文件名 / 归档** | `b4507d1dbf431ac6.bin` |
| **归属家族 / 赛道** | `Snowlight (UNC5174)` / **APT攻击**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-11-14`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `34,627` 字节 |
| **本地落盘路径（永久留存）** | [b4507d1dbf431ac6.bin](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b4507d1dbf431ac6/b4507d1dbf431ac6.bin) |
| **本地归档路径** | [b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip) |
| **父级事件档案** | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 核心发现摘要

2026-11-14 最新捕获的 **`Snowlight`**（UNC5174 标志性轻量级跨平台初始加载器，常用于投放 `VShell` 远控后门）macOS Apple Silicon 原生 **ARM64** 实样（仅 33 KB，魔数 `cffaedfe 0c000001`）。二进制摒弃高层网络库，直接以底层 POSIX `_connect` 套接字向硬编码 C2 **`45[.]192[.]213[.]11`** 发送极简探测请求 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`，并借隐蔽临时路径 **`/tmp/[.]X1-unix`** 与 `/tmp/log_de[.]log` 经 `_chmod` + `_execvp` 拉起二阶段远控。

## 3. 逆向与静态结构实证

- 原生 Apple Silicon ARM64 极简构造：33 KB 独立 Mach-O（`cputype=0x0100000c` ARM64），无 Apple Developer ID 签名，与 Wave 30 同批 2026-12 ARM64 `VShell`（`68112aee`）共同印证 APT 组织已全面将 macOS/Linux 载荷迁至原生 ARM64 架构。
- 明文 C2 与协议指纹：直接提取裸 IP **`45[.]192[.]213[.]11`** 及极简 HTTP 协议模板 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`（上报架构 `a`、主机名 `h`、类型 `t`、进程/端口 `p`）。
- 隐匿临时目录落盘：伪装类 Unix 套接字隐藏点目录 `/tmp/[.]X1-unix` 与日志伪装名 `/tmp/log_de[.]log`，配合 `_chmod` 赋权与 `_execvp` 原地进程替换执行二阶段载荷（如 `VShell`）。

## 4. 完整诱导与攻击链还原

通过定向社工脚本、恶意研发依赖或弱口令边界切入 Apple Silicon macOS -> 静默落地 33 KB `Snowlight` -> 向 `45[.]192[.]213[.]11` 上报主机指纹并拉取二阶段 `VShell` -> 写入 `/tmp/.X1-unix` 赋权并以 `_execvp` 拉起持久远控。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-ARM64-APT-Loader`, `macOS-Tmp-Staging-Execution`
- **诱导心理机制**：`developer-server-initial-access-loader`
- **对抗逃逸特征**：`arm64-native-33kb-minimal-loader`, `raw-socket-custom-http-c2`, `hidden-tmp-x1-unix-staging`
- **分层落地判定**：`SG` 针对无签名极简 ARM64 Mach-O 中出现 `/tmp/.X1-unix` + `GET /?a=%s&h=%s&t=%s&p=%d` + `_execvp` 原语建立精准规则；`HSDR` 在未知进程向 `/tmp/.*` 隐藏文件赋可执行权并随即 `execve` 且直连裸 IP 80/443 时零延迟阻断；`3B-Agent` 关联 `Snowlight -> VShell` 两阶段 APT 链条升级告警。
