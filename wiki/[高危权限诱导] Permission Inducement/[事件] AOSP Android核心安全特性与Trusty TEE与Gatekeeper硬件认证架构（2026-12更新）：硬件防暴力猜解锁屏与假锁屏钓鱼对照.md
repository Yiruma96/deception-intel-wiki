# [事件] AOSP Android核心安全特性与Trusty TEE/Gatekeeper硬件认证架构（2026-12更新）：硬件防暴力猜解锁屏与假锁屏钓鱼对照

- **追踪批次**：`Hop-156A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月1日更新的AOSP Android安全特性总览详述Gatekeeper子系统在Trusty TEE可信执行环境内执行锁屏PIN/图案/密码验证及Weaver硬件限速，解释为何银行木马无法离线破解锁屏而只能用高仿假锁屏覆盖层诱骗受害者亲手画出图案或输入PIN。

## 1. 机制与诱骗面综述

AOSP官方《Android security features》（2026年12月1日更新）阐述了Android底层硬件安全底座：锁屏PIN、图案与密码验证由Gatekeeper子系统在软硬件隔离的Trusty TEE可信执行环境内完成，并结合可选硬件Weaver组件强制执行试错退避限速，使即便取得较高系统权限的恶意软件也无法直接读取或离线暴力破解锁屏凭据。正因如此，现代Android银行木马（如Hook、GodFather、Octo、Anatsa）普遍内置“假锁屏钓鱼模块”——在受害者解锁瞬间叠加高仿系统锁屏界面或借无障碍记录九宫格手势轨迹，诱骗受害者直接交出锁屏PIN以便夜间黑屏自动解锁盗刷。

## 2. 端侧四阶段交互链

1. Android Gatekeeper与Trusty TEE/Weaver硬件隔离锁屏凭据校验，彻底阻断恶意软件离线提取或暴力猜解锁屏密码 → 2. 银行木马为在夜间黑屏自动转账（ATS）前解锁手机，转而通过悬浮窗或全屏Activity渲染高仿原生锁屏界面诱导受害者重新输入PIN/图案，或利用无障碍监听锁屏界面点击坐标 → 3. 窃得锁屏PIN后，木马即可在受害者熟睡时点亮屏幕并借无障碍手势自动输入PIN解锁进入网银 → 4. 端侧防线需严格禁止非SystemUI/Keyguard进程绘制全屏仿锁屏输入界面并拦截无障碍监听锁屏节点

## 3. 核心要点提炼

> AOSP Gatekeeper与Trusty TEE/Weaver硬件锁死锁屏凭据，迫使银行木马普遍采用仿原生假锁屏覆盖层与无障碍轨迹记录诱骗锁屏PIN。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧page-tagger与HSDR应对任何非SystemUI进程渲染的“请输入锁屏密码/解锁图案”全屏覆盖界面直接判定为高危锁屏凭据窃取木马并终止。

## 5. 一手验证来源

- [Android security features - Android Open Source Project](https://source.android.com/docs/security/features)
