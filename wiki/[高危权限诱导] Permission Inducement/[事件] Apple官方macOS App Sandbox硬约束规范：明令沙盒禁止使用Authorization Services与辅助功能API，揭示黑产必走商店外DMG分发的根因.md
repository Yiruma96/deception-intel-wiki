# [事件] Apple官方macOS App Sandbox硬约束规范：明令沙盒禁止使用Authorization Services与辅助功能API，揭示黑产必走商店外DMG分发的根因

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档App Sandbox与《Protecting user data with App Sandbox》明令上架Mac App Store必须开启App Sandbox，且沙盒明确禁止使用Authorization Services与辅助功能（Accessibility）API，从架构层解释为何几乎100%的macOS辅助功能控屏与假提权木马都必须诱导用户脱离App Store经网页DMG/Terminal侧载。

## 1. 机制与诱骗面综述

综合Apple Developer官方《App Sandbox》与《Protecting user data with App Sandbox》：所有通过Mac App Store分发的macOS应用均强制启用App Sandbox，将文件、网络、相机、麦克风、通讯录与日历严格锁在声明权限范围内（内嵌命令行工具亦强制继承宿主沙盒），且文档明文列出了两项被App Sandbox彻底封禁的高危能力——禁止调用Authorization Services API、禁止在辅助类应用中使用Accessibility（辅助功能）API，并给出了通过codesign -dvvv --entitlements -与活动监视器核查沙盒态的方法。这一硬性架构约束直接解释了为何针对macOS的辅助功能控屏、全盘窃密与密码框木马全部集中在App Store之外的恶意广告DMG、假GitHub发行版与ClickFix终端粘贴渠道。

## 2. 端侧四阶段交互链

1. Mac App Store强制App Sandbox彻底封禁Accessibility API与系统提权服务，阻断控屏与全盘窃密木马借官方商店规模化分发 → 2. 黑产因此全面转向搜索引擎恶意广告、假官网与钓鱼邮件分发非沙盒DMG/PKG安装器或ClickFix终端脚本，绕过App Store沙盒约束 → 3. 受害者脱离官方商店运行非沙盒程序后，随即遭遇辅助功能TCC引导、假系统密码框与钥匙串全盘收割 → 4. 端侧SG应利用codesign权限检查对“非App Store来源 + 未启用App Sandbox + 首次运行即索要Accessibility/Full Disk Access”的组合赋予极高危权重

## 3. 核心要点提炼

> Apple强制Mac App Store应用启用App Sandbox并明令禁止沙盒应用调用Accessibility与Authorization Services，直接决定了macOS高危权限木马高度集中于商店外DMG与终端侧载渠道。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应自动校验新落地macOS应用的App Sandbox状态，对非沙盒且无长期信誉背书的商店外应用申请Accessibility或弹出密码窗实施强拦截。

## 5. 一手验证来源

- [App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/app-sandbox)
- [Protecting user data with App Sandbox | Apple Developer Documentation](https://developer.apple.com/documentation/security/protecting-user-data-with-app-sandbox)
