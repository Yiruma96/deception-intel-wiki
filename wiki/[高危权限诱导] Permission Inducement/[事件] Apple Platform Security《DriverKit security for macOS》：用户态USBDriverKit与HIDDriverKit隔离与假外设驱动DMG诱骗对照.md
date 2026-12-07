---
title: "[事件] Apple Platform Security《DriverKit security for macOS》：用户态USBDriverKit与HIDDriverKit隔离与假外设驱动DMG诱骗对照"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-147B"
ui_self_check: "Apple官方DriverKit安全文档明确现代macOS硬件驱动通过System Extensions框架在用户态运行（含USBDriverKit/HIDDriverKit）且宿主App移入废纸篓即自动卸载，戳穿假外设驱动DMG索要sudo密码与关闭系统保护的谎言。"
---

# [事件] Apple Platform Security《DriverKit security for macOS》：用户态USBDriverKit与HIDDriverKit隔离与假外设驱动DMG诱骗对照

## 0. §四.4 界面诱骗一句话自检
> Apple官方DriverKit安全文档明确现代macOS硬件驱动通过System Extensions框架在用户态运行（含USBDriverKit/HIDDriverKit）且宿主App移入废纸篓即自动卸载，戳穿假外设驱动DMG索要sudo密码与关闭系统保护的谎言。

## 1. 事件摘要与核心载体
Apple官方《DriverKit security for macOS》说明了现代macOS外设驱动的标准化安全生命周期：开发者借助DriverKit及其子类框架（USBDriverKit、HIDDriverKit）构建用户态驱动程序，通过System Extensions框架完成安装升级，并在用户将捆绑该驱动的宿主App拖入废纸篓时由系统自动清理卸载，不再需要向系统内核目录写入文件或索取高危特权降级。在钓鱼与恶意广告投放场景中，大量伪装为“打印机/显卡/耳机/蓝牙驱动修复程序”的恶意DMG不仅索要管理员密码，还诱导用户粘贴Terminal命令或开启完全磁盘访问，与DriverKit官方安全规范形成鲜明背离。

## 2. 端侧交互行为链（4 阶段）
1. 用户搜索打印机、扩展坞或音频外设驱动时误入恶意SEO站点，下载伪装为驱动安装包的恶意DMG → 2. 不同于正规DriverKit宿主App经系统扩展框架规范审批，假驱动安装包要求用户在Terminal执行curl/bash脚本，或在自绘密码窗输入管理员密码并授予完全磁盘访问/辅助功能权限 → 3. 受害者误以为“装硬件驱动需要最高权限很正常”而逐一放行，导致窃密木马全面接管设备 → 4. 端侧SG与3B Agent可基于“宣称外设驱动却不走DriverKit/System Extension、反而索要终端执行或TCC磁盘访问”的机制背离精准拦截

## 3. 权威披露核心信号与界面诱骗机制
> macOS DriverKit将外设驱动全面收束至用户态System Extensions并随App卸载自动清除，假驱动DMG索要终端执行或TCC高危权限即为显著异常。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR应对自称“打印机/蓝牙/声卡驱动”却要求在Terminal运行脚本或开启Full Disk Access/Accessibility的安装流程触发高危假驱动拦截。

## 5. 权威一手信源
- [DriverKit security for macOS - Apple Support](https://support.apple.com/guide/security-pdf/driverkit-security-seca48c92d43/web)
