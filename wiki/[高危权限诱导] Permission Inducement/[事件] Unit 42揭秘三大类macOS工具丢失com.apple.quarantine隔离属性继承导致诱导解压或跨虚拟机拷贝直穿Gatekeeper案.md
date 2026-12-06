---
title: "[事件] Unit 42揭秘三大类macOS工具丢失com.apple.quarantine隔离属性继承导致诱导解压或跨虚拟机拷贝直穿Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS用户与虚拟化开发终端"
date: "2024-10"
hop: "Hop-106B"
ui_self_check: "Mac用户从浏览器下载带有隔离标记的恶意压缩包后，若使用iZip等未正确传递隔离属性的第三方解压软件解压、按提示用终端unzip/tar/gzip解压，或通过VMware Fusion拖拽进macOS虚拟机双击运行，释放出的无签名木马均因丢失com.apple.quarantine而零告警直接绕过Gatekeeper。"
---

# [事件] Unit 42揭秘三大类macOS工具丢失com.apple.quarantine隔离属性继承导致诱导解压或跨虚拟机拷贝直穿Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从浏览器下载带有隔离标记的恶意压缩包后，若使用iZip等未正确传递隔离属性的第三方解压软件解压、按提示用终端unzip/tar/gzip解压，或通过VMware Fusion拖拽进macOS虚拟机双击运行，释放出的无签名木马均因丢失com.apple.quarantine而零告警直接绕过Gatekeeper。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42安全团队发表针对macOS第一道防线Gatekeeper底层依赖——`com.apple.quarantine`扩展文件属性（Extended Attribute，本身在macOS上无特殊权限保护，普通进程均可增删）继承断裂的系统性研究：当用户从互联网下载文件时浏览器会自动打上`quarantine`标记以触发首次执行时的Gatekeeper与公证校验；然而研究实测发现**三大类常用工具链在文件流转中彻底丢失了该隔离属性的向下继承**：（1）**第三方归档解压软件**（如处理`.archiver`文件的工具、`iZip`等未向解压产物传递隔离标记，苹果官方回应称由第三方开发者自行负责实现隔离传递）；（2）**桌面虚拟化软件**（如通过`VMware Fusion`的VMware Tools将宿主机带毒文件拷贝至macOS客户机时隔离属性直接脱落）；（3）**系统原生命令行工具**（如`CoinTicker`、`Shlayer`、`Bundlore`惯用的`curl`下载及`unzip`、`tar`、`gzip`命令行解包均不设隔离位），攻击者仅需诱导用户用上述任一方式解包即可零提示直穿Gatekeeper。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将未签名恶意Mac应用封装进特定归档格式（如`.archiver`/`.tar.gz`），或引导用户使用第三方解压工具及命令行下载解包 → 2. 浏览器虽然对初始下载的外层压缩包写入了`com.apple.quarantine`扩展隔离属性 → 3. 用户使用未实现隔离继承的第三方归档器（如`iZip`）、`VMware Fusion`跨机复制或原生`unzip`/`tar`/`gzip`提取内部应用 → 4. 提取出的恶意Mach-O因完全不含`com.apple.quarantine`标记被macOS直接排除在Gatekeeper与公证核查之外，双击零警告静默执行

## 3. 权威披露原话与界面诱骗信号
> Unit 42研究证实，由于macOS扩展属性缺乏权限保护且隔离继承依赖应用自觉实现，第三方归档工具、VMware Fusion跨虚拟机文件复制以及curl、unzip、tar、gzip等原生命令行工具均会导致com.apple.quarantine属性丢失，使解压出的恶意程序免于Gatekeeper扫描。

## 4. 3B Agent 端侧防御与检测要点
填补苹果将隔离继承责任推给第三方开发者的架构缺口：端侧HSDR应在文件系统过滤层（`ES_EVENT_TYPE_NOTIFY_CREATE` / `WRITE`）自行维护“父归档文件带`com.apple.quarantine` → 任意解压/虚拟机共享进程写出的子可执行文件强制补打隔离标签”的强制污点传播（Taint Propagation）机制。

## 5. 权威一手信源
- [Gatekeeper Bypass: How Archive Apps, VMware Fusion & Native CLI Tools Drop com.apple.quarantine Inheritance on macOS - Unit 42](https://unit42.paloaltonetworks.com/gatekeeper-bypass-macos/)
