# [事件] AOSP SELinux强制访问控制与Application Sandbox隔离演进（2026-12更新）：默认拒绝MAC与Protected Confirmation硬件防篡改确认

- **追踪批次**：`Hop-156A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年9–12月更新的AOSP SELinux与Application Sandbox规范详述默认拒绝强制访问控制（Enforcing MAC）、每用户每应用沙盒隔离（API 24+主目录权限收紧）及Android Protected Confirmation硬件可信交易确认，奠定Android底层隔离与高敏确认基线。

## 1. 机制与诱骗面综述

综合AOSP官方《Security-Enhanced Linux in Android》（2026年9月30日更新）与《Application Sandbox》（2026年12月1日更新）：Android以Linux UID自主访问控制（DAC，API 24+收紧应用主目录默认权限防止跨包直读）叠加SELinux默认拒绝的强制访问控制（Enforcing MAC），实现跨物理用户与应用域的严密隔离；同时文档索引的Android Protected Confirmation支持在TEE安全显示环境中呈现不可被OS或覆盖层篡改的高敏交易确认文本，与用户物理电源/音量键确认绑定，构成对抗无障碍自动点击与悬浮窗欺骗的终极硬件UI防线。

## 2. 端侧四阶段交互链

1. AOSP SELinux Enforcing MAC与UID应用沙盒封堵了恶意进程直接越界读取他包私有文件的底层通道 → 2. 攻击者被迫全面转向借无障碍服务与悬浮窗在应用层模拟点击、篡改转账金额显示实施界面欺骗 → 3. 在支持Android Protected Confirmation的设备上，高敏交易摘要在TEE独立可信UI渲染并要求物理按键确认，常规覆盖层与无障碍合成手势彻底失效 → 4. 端侧防线在无硬件Protected Confirmation的常规机型上，则通过HSDR与page-tagger实时监测交易确认页的覆盖遮挡与无障碍自动点击补齐防线

## 3. 核心要点提炼

> AOSP以SELinux默认拒绝MAC与UID沙盒封堵底层越权，并以Android Protected Confirmation在TEE硬件层实现防覆盖、防合成点击的高敏交易确认。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

高敏金融与数字签名应用应评估接入Android Protected Confirmation硬件确认；常规终端依托HSDR严密拦截转账确认页的悬浮窗叠加与无障碍自动点选。

## 5. 一手验证来源

- [Security-Enhanced Linux in Android - Android Open Source Project](https://source.android.com/docs/security/features/selinux)
- [Application Sandbox | Security - Android Open Source Project](https://source.android.com/docs/security/app-sandbox)
