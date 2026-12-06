---
title: "[APT] SideCopy利用虚构社交账号与防务公文快捷方式诱导双击植入ActionRAT远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "南亚（印度、阿富汗）"
date: "2021-12"
hop: "Hop-80B"
ui_self_check: "受害者在即时通讯与资源管理器界面中，被虚构女性社交账号或防务通知话术诱导，下载解压压缩包并双击伪装成PDF与图片图标的恶意快捷方式，在查看前台掩护文件时被植入远控。"
---

# [APT] SideCopy利用虚构社交账号与防务公文快捷方式诱导双击植入ActionRAT远控案

## 0. §四.4 界面诱骗一句话自检
> 受害者在即时通讯与资源管理器界面中，被虚构女性社交账号或防务通知话术诱导，下载解压压缩包并双击伪装成PDF与图片图标的恶意快捷方式，在查看前台掩护文件时被植入远控。

## 1. 事件摘要与核心载体
SideCopy借虚构女性账号与防务主题向南亚军政人员发压缩包，诱导双击伪装PDF图标的快捷方式，弹出掩护公文同时植入ActionRAT远控。

## 2. 端侧交互行为链（4 阶段）
1. 通过社交私信或鱼叉邮件投递防务及交友主题压缩包 → 2. 目标解压并在资源管理器双击伪装PDF图标的快捷方式 → 3. 前台打开真实防务公文或照片降低受骗者警觉 → 4. 后台拉取远程脚本并侧加载部署ActionRAT与AllaKore远控

## 3. 权威披露原话与界面诱骗信号
> These include using decoys posing as operational documents belonging to the military and think tanks and honeytrap-based infections.

## 4. 3B Agent 端侧防御与检测要点
监测压缩包内伪装文档图标快捷方式的执行行为，阻断其后台调用脚本解释器拉取远程载荷。

## 5. 权威一手信源
- [InSideCopy: How this APT continues to evolve its arsenal - Cisco Talos Blog](https://blog.talosintelligence.com/sidecopy/)
- [SideCopy APT: Connecting lures to victims, payloads to infrastructure - Malwarebytes](https://www.malwarebytes.com/blog/threat-intelligence/2021/12/sidecopy-apt-connecting-lures-to-victims-payloads-to-infrastructure)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_SideCopy_PolyglotEmbeddedPDF_MshtaTarLNK_324ab6f3|[sample] APT_SideCopy_PolyglotEmbeddedPDF_MshtaTarLNK_324ab6f3（南亚SideCopy APT 1.43MB多态内嵌真PDF快捷方式Homosexuality - Reforms pdf.lnk：内嵌PDF-1.7真诱饵+远端word.ico图标+mshta与tar联合加载）]]（`sha256:324ab6f36d61` · 本地实样已落盘）
