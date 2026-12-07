# [事件] Android AppOpsManager细粒度操作权审计基线：统一追踪悬浮窗、使用情况统计（USAGE_STATS）与后台敏感权限动态变更

- **追踪批次**：`Hop-154A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Android官方AppOpsManager API规范管理悬浮窗（SYSTEM_ALERT_WINDOW）、应用使用情况访问（GET_USAGE_STATS）、通知监听与剪贴板读写等底层AppOp状态与实时访问回调，揭示恶意软件借GET_USAGE_STATS替代无障碍侦察前台网银App的经典路径。

## 1. 机制与诱骗面综述

Android Developers官方《AppOpsManager API Reference》揭示了Android运行时权限之外真正掌控高危特权开关与行为审计的底层引擎：包括悬浮窗绘制（OPSTR_SYSTEM_ALERT_WINDOW）、应用使用情况统计（OPSTR_GET_USAGE_STATS，即“有权查看使用情况的应用”）、剪贴板读写、麦克风/相机调用等均由AppOps细粒度仲裁并支持异步访问审计。在Android银行木马实战中，当无障碍服务遭遇受限设置阻断时，木马常退而诱骗用户开启“使用情况访问权限（USAGE_STATS）”，借UsageStatsManager持续轮询当前前台运行的网银/钱包包名，一旦命中即刻弹出高仿悬浮窗或全屏钓鱼页。

## 2. 端侧四阶段交互链

1. 银行木马在无法顺利获取无障碍服务时，以“精准统计耗电/清理后台加速”话术诱导用户进入“设置 > 特殊应用访问 > 使用情况访问权限”开启开关 → 2. AppOpsManager将目标应用的OPSTR_GET_USAGE_STATS置为MODE_ALLOWED → 3. 恶意应用随即在后台高频轮询前台包名，精准捕捉受害者打开手机银行或加密钱包的瞬间并弹出高仿钓鱼覆盖层 → 4. 端侧HSDR需将“非清理/非家长控制类侧载应用同时诱获GET_USAGE_STATS与SYSTEM_ALERT_WINDOW”判定为典型无无障碍版银行覆盖木马

## 3. 核心要点提炼

> AppOpsManager掌控悬浮窗与GET_USAGE_STATS等底层特权仲裁，木马常以“耗电统计”诱获使用情况访问权限来替代无障碍精准探测网银前台启动。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG与HSDR应对侧载应用组合申请PACKAGE_USAGE_STATS与SYSTEM_ALERT_WINDOW、并在后台高频轮询金融包名的行为实施高危银行木马拦截。

## 5. 一手验证来源

- [AppOpsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/AppOpsManager)
