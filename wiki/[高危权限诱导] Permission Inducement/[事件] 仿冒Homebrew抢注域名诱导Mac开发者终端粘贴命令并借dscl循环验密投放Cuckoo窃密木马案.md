---
title: "[事件] 仿冒Homebrew抢注域名诱导Mac开发者终端粘贴命令并借dscl循环验密投放Cuckoo窃密木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS开发者"
date: "2026-02"
hop: "Hop-94B"
ui_self_check: "Mac开发者搜索包管理器误入拼写抢注的高仿Homebrew官网点击复制按钮粘贴进Terminal运行后，脚本在终端循环校验开机密码直至通过dscl认证，随即剥离隔离属性洗劫钥匙串、备忘录与二十余款加密钱包。"
---

# [事件] 仿冒Homebrew抢注域名诱导Mac开发者终端粘贴命令并借dscl循环验密投放Cuckoo窃密木马案

## 0. §四.4 界面诱骗一句话自检
> Mac开发者搜索包管理器误入拼写抢注的高仿Homebrew官网点击复制按钮粘贴进Terminal运行后，脚本在终端循环校验开机密码直至通过dscl认证，随即剥离隔离属性洗劫钥匙串、备忘录与二十余款加密钱包。

## 1. 事件摘要与核心载体
Hunt.io与SentinelOne、Moonlock披露针对macOS技术人群的ClickFix与高危权限组合攻击链：攻击者批量抢注高仿Homebrew域名，复刻开发者最熟悉的一键`curl -fsSL`终端安装界面并提供“Copy”按钮将恶意命令写入剪贴板；开发者粘贴进Terminal回车后，一阶段脚本调用`dscl . -authonly`对用户输入的系统密码执行本地死循环真伪核验（输错则重弹直至拿到100%正确的明文开机密码），随后移除quarantine隔离标记、注册LaunchAgent部署Cuckoo Stealer（或弹出“macOS需要访问系统设置”假框），一次性窃空Keychain、Apple Notes及20余款加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 搜索投毒与拼写抢注域名像素级仿冒Homebrew官方安装页诱导Mac开发者点击复制安装命令 → 2. 开发者按日常习惯打开Terminal粘贴执行伪装成标准-fsSL参数的恶意curl管道脚本 → 3. 一阶段脚本通过dscl authonly循环提示并实时校验用户输入的本机密码确保截获真实有效凭据 → 4. 剥离二阶段载荷隔离属性建立LaunchAgent常驻，静音截屏并导出钥匙串、备忘录与二十余款加密钱包

## 3. 权威披露原话与界面诱骗信号
> Hunt.io与Moonlock披露显示，抢注Homebrew域名的ClickFix页面诱导开发者将curl命令粘贴进终端，一阶段脚本调用dscl authonly死循环校验直至获取正确密码（独立安装包亦伪造macOS需访问系统设置弹窗），进而部署Cuckoo窃取钥匙串与Apple Notes。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR + page-tagger拦截浏览器剪贴板注入含陌生域名的`curl | bash`终端命令，并在端侧监控非系统认证进程调用`dscl . -authonly`核验密码后并发读取Keychain与备忘录的行为。

## 5. 权威一手信源
- [Fake Homebrew Typosquats Deliver Cuckoo Stealer via ClickFix and dscl authonly Loop - Hunt.io](https://hunt.io/blog/fake-homebrew-clickfix-cuckoo-stealer-macos)
- [Moonlock & SentinelOne Analysis: Cuckoo Stealer Fake System Settings Prompt & Spyware Capabilities](https://moonlock.com/macos-malware-spyware-and-stealer)
