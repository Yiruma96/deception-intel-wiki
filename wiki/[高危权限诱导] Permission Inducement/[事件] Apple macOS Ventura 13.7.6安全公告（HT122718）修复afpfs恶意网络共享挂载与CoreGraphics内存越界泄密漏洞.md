---
title: "[事件] Apple macOS Ventura 13.7.6安全公告（HT122718）修复afpfs恶意网络共享挂载与CoreGraphics内存越界泄密漏洞"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-05"
hop: "Hop-135B"
ui_self_check: "Apple在macOS Ventura 13.7.6修复诱导挂载恶意AFP网络共享触发系统崩溃（CVE-2025-31240/31237）以及CoreGraphics处理恶意文件导致进程内存内容泄露（CVE-2025-31196）。"
---

# [事件] Apple macOS Ventura 13.7.6安全公告（HT122718）修复afpfs恶意网络共享挂载与CoreGraphics内存越界泄密漏洞

## 0. §四.4 界面诱骗一句话自检
> Apple在macOS Ventura 13.7.6修复诱导挂载恶意AFP网络共享触发系统崩溃（CVE-2025-31240/31237）以及CoreGraphics处理恶意文件导致进程内存内容泄露（CVE-2025-31196）。

## 1. 事件摘要与核心载体
Apple官方安全公告HT122718（macOS Ventura 13.7.6，2025年5月发布）修补了网络文件共享挂载诱导与图形/媒体解析侧的多项高危缺陷：包括诱导用户挂载特制恶意AFP网络共享触发系统异常终止（CVE-2025-31240、CVE-2025-31237）、CoreGraphics解析恶意构造文件引发越界读取并泄露进程内存内容（CVE-2025-31196），以及AppleJPEG/CoreAudio解析崩溃缺陷，为macOS端侧防范恶意网络卷挂载诱骗与文件预览内存泄密补齐版本基线。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过钓鱼邮件、内网共享链接或伪装文档诱导macOS Ventura用户挂载恶意AFP网络共享卷或预览特制图形文件 → 2. 触发afpfs校验缺陷（CVE-2025-31240/31237）引发拒绝服务，或借CoreGraphics越界读（CVE-2025-31196）泄露进程敏感内存 → 3. 结合其他本地提权或权限诱导链路扩大终端入侵面 → 4. 威胁老旧未升级存量Mac设备稳定性与数据机密性

## 3. 权威披露核心信号与界面诱骗机制
> Apple HT122718确认macOS Ventura 13.7.6修复afpfs恶意网络共享挂载缺陷（CVE-2025-31240/31237）与CoreGraphics内存泄露（CVE-2025-31196）。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对外部链接触发的非白名单afp://与smb://网络卷自动挂载弹窗实施拦截，并推动存量Ventura设备及时升级。

## 5. 权威一手信源
- [About the security content of macOS Ventura 13.7.6 (HT122718) - Apple Support](https://support.apple.com/en-us/122718)
