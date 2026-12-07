# [事件] Apple官方macOS公证排错与命令行公证流程规范：强绑定Hardened Runtime门槛与黑产滥用被盗开发者账号公证假安装器对抗

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档《Resolving common notarization issues》与《Customizing the notarization workflow》明确公证强制要求启用Hardened Runtime且支持命令行批量公证插件与外部包，解释黑产购买被盗Apple Developer账号通过命令行自动化公证假DMG安装器以绕过Gatekeeper首次拦截的生态对抗。

## 1. 机制与诱骗面综述

综合Apple Developer官方《Resolving common notarization issues》与《Customizing the notarization workflow》：Apple公证服务强制要求提交的可执行文件全部启用Hardened Runtime（否则报错“The executable does not have the hardened runtime enabled”拒审），并开放命令行自动化公证工作流供第三方打包器、插件与非Xcode产物提交验签。在macOS黑产供应链中，恶意软件即服务（MaaS，如AMOS与部分假会议/假VPN团伙）一方面购买被盗企业或个人Developer ID账号，借助自动化命令行工作流将包裹了混淆加载器的假DMG/PKG提交公证以换取“零Gatekeeper拦截弹窗”的丝滑体验，直至Apple安全团队吊销该开发者证书与公证票据。

## 2. 端侧四阶段交互链

1. 黑产团伙通过黑市采购被盗Apple Developer ID账号，按官方文档要求为恶意加载器开启Hardened Runtime并通过命令行工作流批量提交Apple公证 → 2. 混淆载荷绕过初期静态扫描获得有效公证票据并装订至假DMG安装器，通过恶意广告（Malvertising）精准投放 → 3. 受害者双击运行已公证假DMG时不再弹出“无法验证开发者”硬阻断，大幅提升上钩率，随后遭遇假密码框与TCC引导 → 4. 端侧防线绝不能将“已签名且已公证”等同于安全，必须结合开发者账号新注册/历史信誉、下载来源与运行后osascript/钥匙串行为联动拦截

## 3. 核心要点提炼

> macOS公证虽强制Hardened Runtime门槛，但黑产持续借被盗开发者账号与命令行工作流自动化公证假DMG以消除Gatekeeper阻断弹窗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG与HSDR必须对“低历史信誉/新活跃Developer ID公证软件”保持与未签名软件同等级的行为监控，重点拦截其首次运行即弹出假密码框或读取钥匙串的行为。

## 5. 一手验证来源

- [Resolving common notarization issues | Apple Developer Documentation](https://developer.apple.com/documentation/security/resolving-common-notarization-issues)
- [Customizing the notarization workflow | Apple Developer Documentation](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow)
