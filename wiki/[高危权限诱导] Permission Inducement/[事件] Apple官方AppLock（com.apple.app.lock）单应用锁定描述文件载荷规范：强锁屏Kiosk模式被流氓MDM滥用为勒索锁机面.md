# [事件] Apple官方AppLock（com.apple.app.lock）单应用锁定描述文件载荷规范：强锁屏Kiosk模式被流氓MDM滥用为勒索锁机面

- **追踪批次**：`Hop-153B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档AppLock（com.apple.app.lock）规范单应用模式配置载荷，强制设备仅能运行Payload中指定的唯一App而彻底禁用返回桌面与切换应用，揭示流氓MDM注册诈骗下发AppLock实施强锁屏勒索的底层载荷形态。

## 1. 机制与诱骗面综述

Apple Developer官方《AppLock》（com.apple.app.lock）定义了将受监管Apple设备强制锁定于单一应用（Single App Mode）的配置描述文件载荷：通过AppLock.App指定唯一允许运行的Bundle Identifier，一旦生效，设备开机即自动进入该应用且彻底屏蔽返回主屏幕、多任务切换与进入系统设置移除描述文件的路径。在二手监管机套路贷或流氓MDM接管骗局中，攻击者下发com.apple.app.lock将设备锁死在自制勒索付款页面或虚假催收应用内，使受害者完全丧失正常使用与自救能力。

## 2. 端侧四阶段交互链

1. 受害者购买了暗藏黑产MDM监管的二手设备，或被诱导纳入流氓受监管设备管理 → 2. 攻击者在受害者未按要求付款时，经MDM通道下发包含com.apple.app.lock载荷的配置描述文件，指向预先静默安装的催收/勒索App → 3. 设备瞬间锁死在单一勒索付款界面，无法返回桌面、无法拨打求助电话也无法打开系统设置卸载 → 4. 端侧购机验收与SG审计必须严防非本人机构监管态，并对任何个人设备出现com.apple.app.lock载荷触发最高危告警

## 3. 核心要点提炼

> Apple AppLock载荷（com.apple.app.lock）可将受监管设备彻底锁死在单一应用内并阻断退出与设置访问，构成流氓MDM强锁屏勒索的直接载体。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

个人设备严禁接受外部未知机构监管配置；端侧配置审计应将非专用展示/考试终端出现的com.apple.app.lock标记为高危勒索载荷。

## 5. 一手验证来源

- [AppLock | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/applock)
