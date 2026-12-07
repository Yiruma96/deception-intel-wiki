# [事件] Android权限与IPC安全审计修复手册（2026-12-02发布）：严禁checkCallingOrSelfPermission防困惑代理人与三态无死循环申权

- **追踪批次**：`Hop-156A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月2日发布的Android官方权限安全审计与修复指南系统规范了IPC密码学身份校验（Binder.getCallingUid+hasSigningCertificate）、严禁使用checkCallingOrSelfPermission()以防困惑代理人越权，并确立无死循环重试的三态运行时权限工作流。

## 1. 机制与诱骗面综述

Android Developers于2026年12月2日发布的《Android permission security: Audit and remediation guide》首次以官方工程剧本形式系统梳理了Android权限与跨进程边界的高危缺陷：其一，严禁在Service中使用checkCallingOrSelfPermission()/enforceCallingOrSelfPermission()（在本地调用或丢弃IPC身份时会回退检查宿主自身权限导致Confused Deputy越权），强制改用enforceCallingPermission()并结合Binder.getCallingUid()与PackageManager.hasSigningCertificate()验证调用方签名；其二，明确规范运行时权限三态流程，严禁构建死循环重试弹窗逼迫用户妥协授权；其三，审计contentResolver.persistedUriPermissions防过宽持久URI授权残留。

## 2. 端侧四阶段交互链

1. 恶意低权限App探测同机高权限预装/大厂应用暴露的Bound Service或ContentProvider，利用对方误用checkCallingOrSelfPermission()或信任Intent字符串calling_package发起困惑代理人越权 → 2. 而在前端交互侧，流氓应用刻意违背三态申权规范，在用户拒权后制造死循环弹窗或强跳ACTION_APPLICATION_DETAILS_SETTINGS胁迫授权 → 3. 依据2026年12月官方审计剧本，通过Binder密码学验签与enforceCallingPermission()封堵后端越权，并约束前端拒绝后停止轰炸 → 4. 端侧SG与HSDR可据此同步检测“未验签暴露特权IPC”与“违背三态流程死循环逼权”两类异常

## 3. 核心要点提炼

> Android 2026年12月权限审计手册明令禁用checkCallingOrSelfPermission防困惑代理人越权，并强制三态无死循环运行时权限请求规范。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应将应用在用户拒权后无限循环重弹权限框或强跳设置详情页判定为胁迫式诱权；应用侧须全面改用Binder.getCallingUid()+hasSigningCertificate()验签。

## 5. 一手验证来源

- [Android permission security: Audit and remediation guide - Android Developers](https://developer.android.com/agents/skills/security/android-permissions-security/skill)
