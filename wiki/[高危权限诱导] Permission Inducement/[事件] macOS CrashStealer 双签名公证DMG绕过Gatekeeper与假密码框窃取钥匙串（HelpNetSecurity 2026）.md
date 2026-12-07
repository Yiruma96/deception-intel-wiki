# [事件] macOS CrashStealer 双签名公证DMG绕过Gatekeeper与假密码框窃取钥匙串（HelpNetSecurity 2026）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3/M4 双签名公证 DMG 与假 CrashReporter 密码框  
> **漏洞/事件标识**：`CrashStealer-2026-HNS` ｜ **公开日期**：2026-07-14 ｜ **采集批次**：`Hop 220B`（`v8.7.0`）

## 1. 核心机制与权限边界绕过分析
Jamf Threat Labs 披露的原生 C++ macOS 窃密木马 **CrashStealer**（核心内部类 `MacOSData`）采用罕见的**DMG 容器与内部 `Werkbit.app` 双签名 + 装订公证票据**（Developer ID `Emil Grigorov (WWB7JA7AQV)`），托管于 `werkbit[.]io` 并以会议 PIN 门控定向投递，首次启动即可直接穿透 Gatekeeper；落地后伪装 Apple 原生崩溃报告组件，弹出假系统密码框并在本地校验登录密码后窃取浏览器、加密钱包、密码管理器与钥匙串，经 AES-GCM 加密通过 `libcurl` 外传并自复制重签名持久化。

## 2. 界面诱骗与交互利用面（§0）
全链路叠加四重高拟真诱骗：① 定向会议 PIN 门控下载页；② 双签名公证 `Werkbit Setup` DMG 绕过 Gatekeeper 拦截；③ 伪装 Apple CrashReporter 组件身份；④ 弹出假 macOS 登录密码框并实时本地校验密码真伪，输错即重复逼迫输入。

## 3. 端侧行为序列
1. 受害者被诱导访问 `werkbit[.]io` 并输入定向会议 PIN，下载双签名公证磁盘镜像 `Werkbit Setup`。
2. 挂载 DMG 后运行 `Werkbit.app`（可执行文件 `veltod`），凭合法 Developer ID 与公证票据无警告通过 Gatekeeper。
3. 二阶段伪装 Apple CrashReporter 弹出高拟真系统密码框诱骗用户输入 macOS 登录密码并本地验证。
4. 验证通过后调用 `MacOSData` 类批量窃取钥匙串、浏览器凭据、密码管理器与加密钱包，AES-GCM 加密外传并自重签名持久化。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> ① 下载门控：“请输入会议邀请 PIN 码以下载 Werkbit Setup 安装包。” ② 假系统弹窗：“CrashReporter 需要输入您的 macOS 登录密码以继续系统诊断。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 拦截非 `/System/Library/CoreServices/` 路径下伪装 `CrashReporter` 名称的进程发起密码框弹窗、钥匙串访问及自重签名（`codesign`）行为。 |
| **HSDR（端侧检测响应）** | 拉黑滥用 Developer Team ID `WWB7JA7AQV` 及 `werkbit[.]io` 关联镜像哈希，审计下载目录挂载双签名 DMG 后的外联与 `libcurl` 加密上传。 |
| **page-tagger（界面识别）** | 识别要求输入“会议 PIN / 邀请码”才能下载 `.dmg` 客户端的定向钓鱼落地页。 |
| **3B Agent（端侧智能体）** | 将“新挂载非官方 DMG + 进程伪装系统 CrashReporter 名称 + 弹出密码输入窗 + 随即访问钥匙串/浏览器目录”判定为 M2/M4 窃密链并立即终止。 |

## 6. 一手来源与溯源证据
- [Help Net Security — New macOS Malware (CrashStealer) Steals Passwords by Posing as Apple's Crash-Reporting Tool (Jamf Threat Labs)](https://www.helpnetsecurity.com/2026/07/14/crashstealer-macos-infostealer-password-theft/)
