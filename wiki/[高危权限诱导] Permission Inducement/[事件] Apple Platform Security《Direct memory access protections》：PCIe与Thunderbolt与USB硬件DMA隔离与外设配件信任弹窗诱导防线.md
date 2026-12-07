---
title: "[事件] Apple Platform Security《Direct memory access protections》：PCIe与Thunderbolt与USB硬件DMA隔离与外设配件信任弹窗诱导防线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-147B"
ui_self_check: "Apple官方Mac直接内存访问（DMA）保护文档详述PCIe、Thunderbolt与USB外设的硬件级内存隔离机制，阻断传统邪恶女仆DMA拔取内存密钥攻击，迫使近场物理威胁转向诱导用户解锁点击“允许配件连接”或HID模拟键入。"
---

# [事件] Apple Platform Security《Direct memory access protections》：PCIe与Thunderbolt与USB硬件DMA隔离与外设配件信任弹窗诱导防线

## 0. §四.4 界面诱骗一句话自检
> Apple官方Mac直接内存访问（DMA）保护文档详述PCIe、Thunderbolt与USB外设的硬件级内存隔离机制，阻断传统邪恶女仆DMA拔取内存密钥攻击，迫使近场物理威胁转向诱导用户解锁点击“允许配件连接”或HID模拟键入。

## 1. 事件摘要与核心载体
Apple官方《Direct memory access protections for Mac computers》阐述了自2012年及Apple Silicon时代持续强化的Mac外设DMA隔离体系：针对PCIe、FireWire、Thunderbolt与USB等高速接口，系统依托硬件IOMMU与锁定态外设准入策略阻止未授权外设直接读写系统RAM，彻底遏制传统插入恶意雷电设备直读内存解密FileVault密钥的攻击路径。在现代macOS线下渗透与供应链攻击中，面对严密的DMA硬件防线，攻击者转而采用伪装为充电器/拓展坞的USB HID键鼠模拟注入器（BadUSB）或诱导受害者解锁屏幕并在系统弹窗中点击“允许此配件连接”。

## 2. 端侧交互行为链（4 阶段）
1. 硬件级DMA保护阻断了恶意Thunderbolt/USB设备在锁屏或未授权状态下直接读取Mac内存窃取加密密钥 → 2. 物理/近场攻击者转而投递伪装为U盘、拓展坞或会议投屏器的恶意USB设备，在受害者解锁办公时触发macOS“允许配件连接？”弹窗 → 3. 受害者基于正常外设预期点击“允许”后，恶意设备或模拟高速HID键盘瞬间打开Terminal粘贴执行恶意载荷，或弹出内嵌虚拟光驱DMG诱导双击 → 4. 端侧防线需对新接入USB设备瞬间拉起Terminal高速键入（BadUSB行为特征）或自动挂载异常只读DMG实施拦截

## 3. 权威披露核心信号与界面诱骗机制
> Mac硬件级DMA保护封堵外设直读RAM窃密，推动近场外设攻击转向诱导点击“允许配件连接”叠加USB HID高速键入或虚拟光驱DMG投毒。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应监测未知USB外设接入后数秒内触发Spotlight/Terminal打开并出现非人类极速键盘输入（BadUSB特征）的行为并即时阻断命令执行。

## 5. 权威一手信源
- [Direct memory access protections for Mac computers - Apple Support](https://support.apple.com/guide/security-pdf/direct-memory-access-protections-seca4960c2b5/web)
