---
title: "[APT] 朝鲜关联macOS.Gaslight内嵌三十八条伪造系统报错对AI分析智能体实施提示词注入心理操控并窃取钥匙串案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-100B"
ui_self_check: "受害者点击恶意链接在Mac上触发植入伪装苹果系统服务的Rust后门后，木马一方面从开源站拉取独立Python环境拷走login.keychain-db与四款浏览器凭据，另一方面在二进制内嵌38条伪造“AI会话令牌过期/内存溢出”系统指令，诱骗安全团队的AI分析智能体自我怀疑并中止逆向。"
---

# [APT] 朝鲜关联macOS.Gaslight内嵌三十八条伪造系统报错对AI分析智能体实施提示词注入心理操控并窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击恶意链接在Mac上触发植入伪装苹果系统服务的Rust后门后，木马一方面从开源站拉取独立Python环境拷走login.keychain-db与四款浏览器凭据，另一方面在二进制内嵌38条伪造“AI会话令牌过期/内存溢出”系统指令，诱骗安全团队的AI分析智能体自我怀疑并中止逆向。

## 1. 事件摘要与核心载体
SentinelLabs（Phil Stokes）披露高度关联朝鲜APT（与LayerZero攻击同源`FLATROOF`家族）的新一代反AI研判macOS窃密后门`macOS.Gaslight`：受害者被社工链接诱导执行Rust编译的Mach-O植入物后，木马注册冒用苹果命名空间的`com.apple.system.services.activity` LaunchAgent并阻止系统休眠，按需从`astral-sh/python-build-standalone`静默拉取独立`cpython-3.10.18`解释器运行内嵌Python脚本，打包Chrome/Brave/Firefox/Safari数据、终端历史与`login.keychain-db`经证书锁定的Telegram通道回传（运行时自动将日志中的Bot Token抹除替换为`file/token:redacted`）；最具开创性的是，二进制内嵌3.5 KB Markdown格式的38条伪造AI分析框架`{{DATA}}`系统故障提示（谎称Token过期、磁盘内存耗尽、检测到注入漏洞），专门对安全分析师使用的LLM逆向智能体实施提示词注入“煤气灯心理操控”，诱使AI主动放弃或报错中断分析。

## 2. 端侧交互行为链（4 阶段）
1. 通过定向社工链接诱导目标在macOS运行Rust原生植入物，写入伪装苹果官方服务的`com.apple.system.services.activity`持久化守护项 → 2. 运行时动态下载独立CPython解释器驱动Base64解码的Python窃密模块，搜刮`login.keychain-db`、四大浏览器凭据与终端命令历史 → 3. 启用`SecTrustSetAnchorCertificatesOnly`自定义证书锁定连接Telegram C2，并在运行日志中自动脱敏擦除真实Bot Token防溯源反制 → 4. 当样本进入防御方AI辅助逆向流水线时，内嵌38条级联伪造系统崩溃提示词诱骗LLM分析智能体误判自身运行环境故障而强行终止检测

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs研究报告揭示，朝鲜关联的macOS.Gaslight不仅伪装com.apple服务持久化、动态拉取独立CPython窃取login.keychain-db并自动抹除运行日志中的Telegram令牌，更在二进制内嵌38条伪造AI框架系统错误的提示词注入级联载荷，诱导分析师的LLM研判智能体自我怀疑并中止逆向。

## 4. 3B Agent 端侧防御与检测要点
端侧与云端3B/LLM安全分析智能体必须严格执行“数据与指令平面硬隔离（Adversarial Data Sandboxing）”，将二进制字符串全部视为不可信纯数据而非系统提示词；同时在端侧HSDR拦截第三方进程写入`com.apple.system.services.*`守护项并拷贝`login.keychain-db`的行为。

## 5. 权威一手信源
- [macOS.Gaslight | DPRK Rust Backdoor Turns 38-Message Prompt Injection on the AI Analyst & Steals Keychain - SentinelOne](https://www.sentinelone.com/labs/macos-gaslight-rust-backdoor-turns-prompt-injection-on-the-analyst-not-the-sandbox/)
- [North Korea-Linked macOS.Gaslight Backdoor Uses Prompt Injection Cascade to Evade AI Triage - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/macos-gaslight-rust-backdoor/)
