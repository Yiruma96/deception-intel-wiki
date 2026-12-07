# [事件] Android官方Direct Boot开发指南：ACTION_USER_UNLOCKED与DE/CE加密存储分离及无障碍服务锁屏期自启审计边界

- **追踪批次**：`Hop-159A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Android官方开发指南Support Direct Boot mode明确仅闹钟、重要短信通知与TalkBack等无障碍服务适合在Direct Boot期间运行，并界定了DE/CE存储隔离、ACTION_USER_UNLOCKED前台唤醒与Device Admin检测ENCRYPTION_STATUS_ACTIVE_PER_USER的规范，为端侧审计恶意无障碍/设备管理器借锁屏期抢跑提供开发级基线。

## 1. 机制与诱骗面综述

依据Android Developers官方《Support Direct Boot mode》指南：系统在开机尚未首次解锁（Direct Boot）期间，仅允许显式声明`directBootAware`的少数核心类别应用（闹钟、关键短信通知与无障碍服务如TalkBack）访问设备加密存储（DE），严禁将用户私密信息存入DE目录（必须存于首次解锁后才开放的CE目录）；应用需通过监听`ACTION_USER_UNLOCKED`（前台即时响应）或`ACTION_BOOT_COMPLETED`（后台延迟响应）衔接解锁后流程，且设备管理类应用需检查`ENCRYPTION_STATUS_ACTIVE_PER_USER`。恶意无障碍木马与锁屏勒索软件常违规滥用`directBootAware`配合`ACTION_USER_UNLOCKED`，在用户刚解锁屏幕的毫秒瞬间抢先拉起全屏伪造锁屏/钓鱼弹窗或立即启动隐藏后台窃密服务。

## 2. 端侧四阶段交互链

1. 恶意无障碍或假设备管理App在清单中违规为非辅具组件声明`directBootAware="true"`，并注册监听`ACTION_USER_UNLOCKED`广播 → 2. 设备重启停留在锁屏界面时，恶意组件已在DE上下文中提前常驻就绪，规避常规应用的延迟启动约束 → 3. 受害者完成首次锁屏解锁瞬间，恶意应用第一时间捕获`ACTION_USER_UNLOCKED`并弹出仿系统“解锁后安全验证/系统修复”全屏诱导界面 → 4. 受害者在刚开机注意力分散状态下误输凭证或按诱导授予更多高危权限

## 3. 核心要点提炼

> 非正规闹钟/短信/屏幕阅读器类App却声明`directBootAware`并在`ACTION_USER_UNLOCKED`瞬间拉起敏感弹窗，是端侧识别高危无障碍与锁屏抢跑诱骗的精准行为指标。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态审计中标记非辅具/非通讯白名单App声明`directBootAware`并监听`ACTION_USER_UNLOCKED`的异常组合；HSDR需在首次解锁后10秒窗口期内严控第三方应用突然弹出全屏密码/权限诱导窗；page-tagger应识别“开机安全校验/解锁后系统修复”伪系统界面并拦截。

## 5. 一手验证来源

- [Support Direct Boot mode | Security - Android Developers](https://developer.android.com/privacy-and-security/direct-boot)
