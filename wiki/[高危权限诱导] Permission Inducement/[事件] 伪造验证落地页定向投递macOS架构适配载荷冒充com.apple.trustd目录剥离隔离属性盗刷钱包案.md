---
title: "[事件] 伪造验证落地页定向投递macOS架构适配载荷冒充com.apple.trustd目录剥离隔离属性盗刷钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-98B"
ui_self_check: "Mac用户轻信网页虚假人机验证提示运行脚本后，加载器先探测arm64或Intel芯片架构下载对应窃密二进制，特意新建冒充苹果证书管理服务的com.apple.trustd缓存目录伪装成com.apple.verified并执行xattr清除隔离属性洗劫钥匙串。"
---

# [事件] 伪造验证落地页定向投递macOS架构适配载荷冒充com.apple.trustd目录剥离隔离属性盗刷钱包案

## 0. §四.4 界面诱骗一句话自检
> Mac用户轻信网页虚假人机验证提示运行脚本后，加载器先探测arm64或Intel芯片架构下载对应窃密二进制，特意新建冒充苹果证书管理服务的com.apple.trustd缓存目录伪装成com.apple.verified并执行xattr清除隔离属性洗劫钥匙串。

## 1. 事件摘要与核心载体
Huntress威胁研究团队于2026年8月披露托管于防弹主机基础设施、专门洗劫macOS加密货币钱包与钥匙串的精细化伪装攻击链：受害者在虚假CAPTCHA验证界面被诱导触发终端引导加载器后，脚本依次调用`ioreg`、`system_profiler`与`uname -m`精准识别Mac硬件序列号及处理器架构（`arm64`或`x86_64`）以拉取对应原生Mach-O载荷；为逃避人工排查与EDR路径规则，脚本专门创建模仿macOS核心数字证书信任守护进程命名的`$HOME/Library/Caches/com.apple.trustd`目录，将恶意二进制重命名为极具欺骗性的`com.apple.verified`赋权，并显式调用`xattr -d com.apple.quarantine`确保启动时零Gatekeeper弹窗告警，瞬间抽空macOS Keychain密码与多链钱包资产。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面弹出伪造人机验证步骤，诱导Mac用户触发第一阶段环境画像与加载脚本 → 2. 脚本调用`ioreg`与`uname -m`甄别真机硬件及Apple Silicon/Intel架构，定向下载匹配的原生Mach-O窃密程序 → 3. 在用户缓存下创建高仿系统证书服务的`~/Library/Caches/com.apple.trustd/`目录，将木马伪装命名为`com.apple.verified` → 4. 执行`chmod +x`与`xattr -d com.apple.quarantine`抹除Gatekeeper警告标志，静默读取macOS钥匙串凭据并掏空桌面加密钱包

## 3. 权威披露原话与界面诱骗信号
> Huntress于2026年8月发布的调查报告披露，该macOS盗币木马借虚假CAPTCHA骗局触发后，会探测arm64架构并在$HOME/Library/Caches/下创建仿冒系统证书进程的com.apple.trustd目录，将载荷命名为com.apple.verified且执行xattr -d移除Gatekeeper隔离位以无感窃取钥匙串和钱包。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层建立系统守护进程名称保留字防伪规则：严禁任何位于用户目录（`~/Library/Caches/`或`~/Library/Application Support/`）下的无Apple官方签名二进制冒用`trustd`、`com.apple.verified`等安全子系统标识运行。

## 5. 权威一手信源
- [Wallet-Depleting macOS Malware Spoofs com.apple.trustd & Strips Gatekeeper Bit via Fake CAPTCHA - Huntress](https://www.huntress.com/blog/mac-crypto-draining-malware)
