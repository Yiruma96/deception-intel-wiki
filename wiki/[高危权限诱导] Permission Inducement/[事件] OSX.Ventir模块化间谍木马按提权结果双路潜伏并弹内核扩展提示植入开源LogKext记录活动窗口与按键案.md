---
title: "[事件] OSX.Ventir模块化间谍木马按提权结果双路潜伏并弹内核扩展提示植入开源LogKext记录活动窗口与按键案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2014-10"
hop: "Hop-93B"
ui_self_check: "受害者在Mac运行伪装程序触发系统扩展或组件安装弹窗放行后，隐藏目录.local下被释放多枚守护监控模块与开源内核驱动updated.kext，全天候将当前前台窗口标题与敲击的每一个字符记入隐藏日志。"
---

# [事件] OSX.Ventir模块化间谍木马按提权结果双路潜伏并弹内核扩展提示植入开源LogKext记录活动窗口与按键案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Mac运行伪装程序触发系统扩展或组件安装弹窗放行后，隐藏目录.local下被释放多枚守护监控模块与开源内核驱动updated.kext，全天候将当前前台窗口标题与敲击的每一个字符记入隐藏日志。

## 1. 事件摘要与核心载体
卡巴斯基与Intego联合剖析在单一Mach-O数据段内暗藏多枚子二进制的模块化macOS间谍木马OSX/Ventir：投放器一运行即调用geteuid()探测是否已骗得root权限——若持有root权限则写入/Library/.local与LaunchDaemons并尝试加载改编自开源项目的内核级键盘记录驱动/System/Library/Extensions/updated.kext（触发系统扩展加载提示窗）；若仅普通用户权限则自动降级潜伏进~/Library/.local启动EventMonitor代理，实时记录当前活动窗口名称与全部按键至隐藏.logfile外传。

## 2. 端侧交互行为链（4 阶段）
1. 诱导Mac用户下载执行在__data数据段内嵌多枚子模块的64位伪装Mach-O投放器 → 2. 调用geteuid探测当前特权等级决定走系统级LaunchDaemons或用户级LaunchAgents双路驻留 → 3. 在高权限下弹出组件提示部署updated.kext开源内核级键盘驱动，无root时则拉起EventMonitor用户态监控 → 4. 由updated守护进程互相拉起防杀，实时采集当前焦点窗口标题与按键映射写入隐藏.local/.logfile回传

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基与Intego技术报告显示，OSX.Ventir投放器内置多枚隐藏Mach-O模块并检测root权限状态：有root时向系统扩展目录安装触发弹窗提示的开源键盘驱动updated.kext，无root时也在隐藏.local目录运行EventMonitor同步记录活动窗口名与按键。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层拦截单Mach-O数据段解包释放隐藏目录（`.local`）互相守护进程组，并严禁加载未公证第三方内核扩展（kext）或无授权EventMonitor全局按键监听。

## 5. 权威一手信源
- [The Ventir Trojan: Assemble Your MacOS Modular Spy & LogKext Keylogger - Kaspersky Securelist](https://securelist.com/the-ventir-trojan-assemble-your-macos-spy/67267/)
- [Ventir Trojan Intercepts Keystrokes and Active Window Titles on Mac - Intego](https://www.intego.com/mac-security-blog/ventir-trojan-intercepts-keystrokes-from-mac-os-x-computers/)
