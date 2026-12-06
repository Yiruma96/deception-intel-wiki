---
title: "[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-06"
hop: "Hop-82A"
ui_self_check: "受害者在伪装苹果账户助手与系统安全检查组件触发的macOS隐私授权界面，被实用工具正常运行需系统权限的表象误导，诱导授予屏幕录制、辅助功能与完全磁盘访问TCC权限。"
---

# [事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装苹果账户助手与系统安全检查组件触发的macOS隐私授权界面，被实用工具正常运行需系统权限的表象误导，诱导授予屏幕录制、辅助功能与完全磁盘访问TCC权限。

## 1. 事件摘要与核心载体
JokerSpy借木马化二维码工具释放伪装苹果账户助手与安全检查组件的自签名程序，探测活动窗口并诱导授予录屏、辅助功能与完全磁盘访问权限。

## 2. 端侧交互行为链（4 阶段）
1. 借木马化开源二维码生成工具运行跨平台后门下载苹果账户助手组件 → 2. 释放伪装系统安全检查标识的自签名通用二进制探测设备空闲状态 → 3. 调用系统接口核验并触发屏幕录制、辅助功能与完全磁盘访问权限请求 → 4. 驻留共享目录建立持久化反向通道并执行主机侦察与屏幕监控

## 3. 权威披露原话与界面诱骗信号
> xcc checks for permissions managed by Apple's TCC (Transparency, Consent and Control), such as Full Disk Access, Screen Recording and Accessibility.

## 4. 3B Agent 端侧防御与检测要点
审计冒用苹果系统前缀却仅具临时自签名的二进制，拦截其异常探测屏幕录制与辅助功能权限接口行为。

## 5. 权威一手信源
- [Fragments of Cross-Platform Backdoor Hint at Larger Mac OS Attack - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/fragments-of-cross-platform-backdoor-hint-at-larger-mac-os-attack)
- [JokerSpy | Unknown Adversary Targeting Organizations with Multi-Stage macOS Malware - SentinelOne](https://www.sentinelone.com/blog/jokerspy-unknown-adversary-targeting-organizations-with-multi-stage-macos-malware/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MB_UnsignedTCCSpyMachO_f409b059|[sample] macOS_MB_UnsignedTCCSpyMachO_f409b059（98KB无签名x86_64 macOS TCC监控二进制：直接调用CGEventTap/AXIsProcessTrusted/TCC接口采集屏幕按键）]]（`sha256:f409b059205d` · 本地实样已落盘）
- [[samples/[sample] macOS_JokerSpy_XProtectCheckTCC_d8950750|[sample] macOS_JokerSpy_XProtectCheckTCC_d8950750（JokerSpy定向后门xcc：伪装XProtectCheck探测AXIsProcessTrusted无障碍与TCC权限+sh.py远控）]]（`sha256:d895075057e4` · 本地实样已落盘）
