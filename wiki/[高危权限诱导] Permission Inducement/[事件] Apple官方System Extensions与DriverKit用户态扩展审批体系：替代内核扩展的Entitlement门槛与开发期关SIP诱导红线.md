# [事件] Apple官方System Extensions与DriverKit用户态扩展审批体系：替代内核扩展的Entitlement门槛与开发期关SIP诱导红线

- **追踪批次**：`Hop-158B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方专页System Extensions and DriverKit明确macOS将网络扩展、端点安全与硬件驱动全面迁至用户态并强制经Apple审批专属Entitlement，同时点明仅在开发测试未获批扩展时才需临时关闭SIP，直接划清了正规驱动/安全软件与恶意程序借“安装驱动需关闭SIP”实施M2/M3诱骗的红线。

## 1. 机制与诱骗面综述

依据Apple Developer官方《System Extensions and DriverKit》规范：macOS通过用户态运行的`System Extensions`（涵盖Network Extensions与Endpoint Security）及`DriverKit`（USB/Serial/NIC/HID驱动）彻底取代高危内核扩展（KEXT），扩展安装后作用于全系统所有用户，且正式分发必须获得Apple官方审批的受限Entitlement。文档同时明确：只有在开发者本地调试尚未获批的扩展时才允许临时关闭System Integrity Protection（SIP）。在野macOS假硬件驱动、假外设工具与假安全清理软件（M2/M3）却常利用这一技术细节反向施骗——在假DMG/PKG安装器中向普通消费者宣称“由于系统限制，请先重启进入恢复模式执行`csrutil disable`关闭保护，再在系统设置中批准本扩展”，一旦得手便同时破坏SIP基线并植入全局系统级恶意组件。

## 2. 端侧四阶段交互链

1. 受害者下载运行伪装为“外设增强驱动”“免费VPN底层加速引擎”或“系统清理内核组件”的macOS假DMG/PKG安装包 → 2. 安装器因缺乏Apple审批的System Extension Entitlement无法正常加载，遂弹出高仿真技术故障指引页 → 3. 页面诱导普通用户在“系统设置 > 隐私与安全性”反复点选允许加载未签名/异常扩展，甚至教唆重启进恢复模式关闭SIP以“绕过系统驱动拦截” → 4. 一旦用户照做，攻击者即在削弱的系统防护下植入全用户生效的持久化网络劫持或监控组件

## 3. 核心要点提炼

> 正式分发的macOS System Extension与DriverKit必须持有Apple官方审批Entitlement且绝不要求终端用户关闭SIP，任何消费端安装包诱导关SIP或强行批准未公证扩展均属高危M2/M3诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应核验所有请求激活的System Extension是否具备合法公证与Apple签发Entitlement；HSDR需拦截假安装器引导打开恢复模式/终端关闭SIP的行为链；page-tagger与3B Agent应对安装界面出现“关闭SIP”“csrutil disable”“强制允许未知系统扩展”等话术触发强阻断。

## 5. 一手验证来源

- [System Extensions and DriverKit - Apple Developer](https://developer.apple.com/system-extensions/)
