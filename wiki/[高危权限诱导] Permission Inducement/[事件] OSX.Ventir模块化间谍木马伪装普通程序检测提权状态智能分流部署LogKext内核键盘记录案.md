---
title: "[事件] OSX.Ventir模块化间谍木马伪装普通程序检测提权状态智能分流部署LogKext内核键盘记录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2014-10"
hop: "Hop-88B"
ui_self_check: "受害者在macOS端受诱骗运行伪装Mach-O投放程序（若授予管理员权限），后台静默在隐藏.local目录组装释放后门守护进程并加载开源内核扩展截获全局键盘输入。"
---

# [事件] OSX.Ventir模块化间谍木马伪装普通程序检测提权状态智能分流部署LogKext内核键盘记录案

## 0. §四.4 界面诱骗一句话自检
> 受害者在macOS端受诱骗运行伪装Mach-O投放程序（若授予管理员权限），后台静默在隐藏.local目录组装释放后门守护进程并加载开源内核扩展截获全局键盘输入。

## 1. 事件摘要与核心载体
卡巴斯基披露模块化macOS间谍木马Trojan-Dropper.OSX.Ventir.a：攻击者将多个Mach-O功能子模块隐藏在主投放程序的__data数据段中诱导用户运行；启动瞬间调用geteuid检测是否已获取管理员root提权——若具备root权限则直接写入系统级/Library/LaunchDaemons并加载定制开源内核级键盘记录驱动LogKext，否则自动降级写入用户态LaunchAgents实现全天候监控。

## 2. 端侧交互行为链（4 阶段）
1. 诱导macOS终端用户下载运行__data段内嵌多枚加密子模块的伪装Mach-O投放器 → 2. 启动即调用geteuid判断用户是否已授予管理员提权以决定系统级或用户态驻留路径 → 3. 在隐藏Library/.local目录释放updated与reweb互保守护进程防止用户在监视器强杀 → 4. 在提权环境下静默加载改装的LogKext内核扩展拦截记录全局密码击键并打包回传

## 3. 权威披露原话与界面诱骗信号
> Trojan-Dropper.OSX.Ventir.a hides multiple Mach-O files in its __data section, checks whether it has root access via geteuid() to install LaunchDaemons or LaunchAgents, and deploys a keylogger based on an open-source kernel extension LogKext.

## 4. 3B Agent 端侧防御与检测要点
通过SG检测单个Mach-O二进制__data段嵌套多枚可执行镜像的Dropper结构，并依托macOS内核扩展审批与HSDR阻断未授权加载LogKext击键监听模块。

## 5. 权威一手信源
- [The Ventir Trojan: assemble your MacOS modular spy and keylogger](https://securelist.com/the-ventir-trojan-assemble-your-macos-spy/67267/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Ventir_KeychainLogKext_59539ff9]] — 真实 Objective-See `Ventir.zip` 实测核心二进制（`59539ff9af82`，87 KB），链接 `ApplicationServices`/`Carbon`，明文操作 `Keychains/System.keychain` 并指向硬编码 C2 `220[.]175[.]13[.]250:82`，按是否获 root 提权智能分流部署开源 LogKext 内核键盘记录。
