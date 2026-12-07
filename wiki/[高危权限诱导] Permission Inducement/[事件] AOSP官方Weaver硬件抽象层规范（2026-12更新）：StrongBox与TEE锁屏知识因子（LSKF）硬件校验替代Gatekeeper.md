# [事件] AOSP官方Weaver硬件抽象层规范（2026-12更新）：StrongBox与TEE锁屏知识因子（LSKF）硬件校验替代Gatekeeper

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Weaver（2026-12-01更新）明确IWeaver.aidl硬件抽象层依托StrongBox安全芯片或TEE可信应用完成锁屏知识因子（PIN/图案/密码）槽位校验与硬件限流（Android 17+强烈推荐全机型部署），直接印证第三方应用无法合法校验设备锁屏凭证、任何应用层假锁屏输入框皆属高危诱骗。

## 1. 机制与诱骗面综述

依据AOSP官方《Weaver》规范（2026-12-01更新）：自Android 8.1引入并在Android 14+演进为AIDL接口（`IWeaver.aidl`）的Weaver HAL，已取代Gatekeeper承担锁屏知识因子（LSKF：PIN、图案、密码）的核心验证与硬件防爆破限流职责（Gatekeeper仅保留硬件AuthToken签发角色）。在支持StrongBox的设备（Android 9+ CDD 9.11.2要求）上，Weaver运行于独立安全芯片（SE），将凭证映射至固定槽位；无SE设备亦可在Trusty TEE中部署，且Android 17+强烈建议全机型启用。由于LSKF槽位校验完全封闭在硬件安全通道内，在野银行木马（如HookBot、ToxicPanda、Anatsa）只能通过高仿真伪造锁屏覆盖层诱骗用户亲手交出明文PIN/图案。

## 2. 端侧四阶段交互链

1. 恶意无障碍或悬浮窗木马因无法触碰StrongBox/TEE内的Weaver槽位，无法直接解开用户真实锁屏凭证 → 2. 木马在受害者解锁或打开金融应用前夕，利用悬浮窗叠加高仿原生锁屏数字键盘或九宫格界面，谎称“系统安全芯片需二次核验锁屏密码” → 3. 受害者在视觉混淆下输入真实PIN或图案，明文凭证瞬间被恶意进程截取并回传攻击者 → 4. 攻击者后续借助夜间黑屏远控唤醒屏幕，用窃得的明文PIN通过真实Weaver校验解锁设备并掏空银行账户

## 3. 核心要点提炼

> Weaver HAL将LSKF校验牢牢锁死在StrongBox/TEE槽位内，任何非`com.android.systemui`进程弹出的“验证锁屏PIN/图案”界面均可零误报判定为凭证诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需严格校验锁屏输入窗口归属进程，对非SystemUI进程绘制的数字PIN键盘、九宫格或含“安全芯片核验锁屏密码”语义的悬浮窗即时阻断；page-tagger与3B Agent应精准识别假锁屏UI特征并触发强警告。

## 5. 一手验证来源

- [Weaver | Security | Android Open Source Project](https://source.android.com/docs/security/features/authentication/weaver)
