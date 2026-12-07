---
title: "[事件] Apple Platform Security《Verifying accessories》与《Bluetooth security》：MFi证书配件核验与恶意蓝牙HID与外设配对诱导防线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-148B"
ui_self_check: "Apple官方配件核验与蓝牙安全文档详述MFi硬件认证证书（覆盖Thunderbolt/Lightning/USB-C/蓝牙）及蓝牙连接安全边界，对应近场伪造蓝牙键鼠（HID）配对弹窗诱导连接并自动键入Terminal恶意命令的攻击面。"
---

# [事件] Apple Platform Security《Verifying accessories》与《Bluetooth security》：MFi证书配件核验与恶意蓝牙HID与外设配对诱导防线

## 0. §四.4 界面诱骗一句话自检
> Apple官方配件核验与蓝牙安全文档详述MFi硬件认证证书（覆盖Thunderbolt/Lightning/USB-C/蓝牙）及蓝牙连接安全边界，对应近场伪造蓝牙键鼠（HID）配对弹窗诱导连接并自动键入Terminal恶意命令的攻击面。

## 1. 事件摘要与核心载体
综合Apple官方《Verifying accessories for Apple devices and services》与《Bluetooth security》：MFi授权配件通过Thunderbolt、Lightning、USB-C或蓝牙接入时须出示Apple颁发的硬件认证证书以证明其经审验合法性；然而在通用蓝牙HID（键盘/鼠标）协议层，未经MFi认证的通用输入外设仍可请求与Mac或移动设备配对。在近场物理渗透与咖啡馆攻击中，攻击者可利用便携蓝牙HID注入设备伪装为“AirPods / Magic Keyboard / 会议室音响”发起配对弹窗诱骗受害者点击“连接”，连接成功瞬间即可模拟Mac键盘快捷键打开Spotlight与Terminal键入恶意curl/bash下载执行链。

## 2. 端侧交互行为链（4 阶段）
1. 公共场所近场攻击者使用伪装蓝牙HID设备广播常见外设名称，诱导目标Mac或手机用户弹出系统蓝牙配对确认窗 → 2. 受害者误以为是周边常用外设点击“连接/配对” → 3. 恶意设备立刻以蓝牙键盘身份向Mac高速发送快捷键打开Terminal并注入一行式恶意下载执行命令，实现零触碰物理落地 → 4. 端侧HSDR需对新配对未知蓝牙HID设备接入后数秒内自动唤起Terminal并高速键入Shell命令的异常序列实施硬阻断

## 3. 权威披露核心信号与界面诱骗机制
> 尽管Apple通过MFi证书核验授权配件，通用蓝牙HID外设配对仍可能被近场攻击者伪装诱连，并在连接瞬间模拟键入Terminal执行恶意载荷。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应将“未知蓝牙HID设备刚完成配对即在数秒内触发Terminal打开与高频字符注入”判定为恶意HID注入攻击并立即暂停输入与命令执行。

## 5. 权威一手信源
- [Verifying accessories for Apple devices and services - Apple Support](https://support.apple.com/guide/security-pdf/verifying-accessories-sec70a4f377d/web)
- [Bluetooth security - Apple Support](https://support.apple.com/guide/security-pdf/bluetooth-security-sec82597d97e/web)
