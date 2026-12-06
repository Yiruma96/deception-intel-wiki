---
title: "[事件] Achilles漏洞利用受限ACL归档阻止Safari写入隔离属性诱导双击突破Gatekeeper与锁定模式案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-12"
hop: "Hop-90A"
ui_self_check: "高危用户即便开启了macOS Ventura锁定模式（Lockdown Mode），在Safari点击下载特制压缩包自动解压后双击内部伪装应用图标时，仍因缺失quarantine隔离属性零警告绕过Gatekeeper运行。"
---

# [事件] Achilles漏洞利用受限ACL归档阻止Safari写入隔离属性诱导双击突破Gatekeeper与锁定模式案

## 0. §四.4 界面诱骗一句话自检
> 高危用户即便开启了macOS Ventura锁定模式（Lockdown Mode），在Safari点击下载特制压缩包自动解压后双击内部伪装应用图标时，仍因缺失quarantine隔离属性零警告绕过Gatekeeper运行。

## 1. 事件摘要与核心载体
微软威胁情报团队披露macOS Gatekeeper绕过漏洞Achilles（CVE-2022-42821）：攻击者构造携带特殊限制性访问控制列表（ACL，禁止writeextattr写入扩展属性）的AppleDouble格式ZIP归档；当受害者通过Safari浏览器下载并由归档实用工具解压后，系统无法向内部伪装应用写入com.apple.quarantine隔离标记，导致用户双击打开假应用时Gatekeeper与公证机制完全失效（且连Apple针对高危人群的Lockdown Mode亦无法防御此类社工双击执行）。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者制作封装限制性ACL（拒绝写入扩展属性）的AppleDouble格式伪装应用ZIP包 → 2. 诱导受害者通过Safari访问钓鱼链接下载归档（若开启安全文件自动打开则自动解压） → 3. 受ACL阻断影响Safari与解压进程无法向落地应用捆绑包附加com.apple.quarantine标记 → 4. 用户双击伪装应用图标时因无隔离标记直接跳过Gatekeeper与锁定模式拦截执行木马

## 3. 权威披露原话与界面诱骗信号
> Microsoft discovered Achilles (CVE-2022-42821), leveraging restrictive ACLs in archives to prevent Safari from setting the quarantine attribute so downloaded fake apps bypass Gatekeeper and notarization—even when macOS Lockdown Mode is enabled.

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层监控浏览器与Archive Utility子进程解压落地的所有可执行Bundle，若发现携带阻止写入扩展属性的异常ACL规则立即剥离执行权并补打隔离标签。

## 5. 权威一手信源
- [Gatekeeper's Achilles Heel: Unearthing a macOS Quarantine Bypass Vulnerability](https://www.microsoft.com/en-us/security/blog/2022/12/19/gatekeepers-achilles-heel-unearthing-a-macos-vulnerability/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Inqtana_Bluetooth_OBEX_RFCOMM_Worm_83e4e135|macOS Inqtana / Niqtana（660KB 蓝牙 OBEX/RFCOMM 近场蠕虫与 Launchd 驻留实样）]]（`83e4e13561e9`，`macOS`，永久落盘验证）
