# [事件] ThreatFabric剖析Bazuka安卓全能欺诈框架（2026-11）：23模块与四路无障碍夺权链及关停Play Protect机制

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：ThreatFabric 2026-11-18技术报告披露全能型Android欺诈框架Bazuka（含Dropper、核心与23个功能模块），通过四路机制（ACCESSIBILITY_SETTINGS意图、篡改enabled_accessibility_services、self_adb的rebind_accessibility与A11Y_REBIND广播）夺取无障碍服务，并借无障碍自动关停Google Play Protect与投放叠加层窃密（A1+A2+A5）。

## 1. 机制与诱骗面综述

依据ThreatFabric 2026年11月18日发布的《Bazuka: The Fraud Framework That Can Do It All》深度报告：Bazuka是一套模块化Android欺诈框架（由Dropper、核心载荷与23个按需下发模块构成），覆盖键盘记录、悬浮窗钓鱼、2FA/SMS拦截、NFC中继、加密货币地址替换与远程控屏。其权限诱导与维持机制极具代表性：核心载荷内置专用悬浮窗引导机制迫使用户授予无障碍服务，并通过四条并行路径夺取与恢复无障碍权限——（1）带`FLAG_ACTIVITY_NEW_TASK`（`268435456`）拉起`android.settings.ACCESSIBILITY_SETTINGS`；（2）尝试直接修改安全设置`enabled_accessibility_services`；（3）通过`self_adb`模块执行`rebind_accessibility`指令；（4）由Dropper发送`com.guidocool.cryptomanager.action.A11Y_REBIND`自定义广播重启绑定；得手后立即借助无障碍自动点击关闭Google Play Protect。

## 2. 端侧四阶段交互链

1. 攻击者以NFC支付或加密管理工具名义诱导受害者侧载Bazuka Dropper并下载核心与23个C2定制模块 → 2. 核心载荷弹出引导悬浮窗并携带`268435456`标志拉起系统无障碍设置页，催促用户开启无障碍服务 → 3. 一旦无障碍被用户关闭或系统回收，Bazuka立即调用`self_adb`的`rebind_accessibility`指令或Dropper的`A11Y_REBIND`广播重新夺回控制权 → 4. 稳定持权后，恶意无障碍服务自动导航至Google Play关停Play Protect，随后在网银登录瞬间叠加像素级钓鱼层并窃取输入与短信验证码

## 3. 核心要点提炼

> Bazuka的“悬浮窗诱导 + 四路无障碍自愈（含`self_adb`重绑）+ 自动关停Play Protect”构成了当前Android A1无障碍欺诈框架的最高对抗形态。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需严防非系统无障碍服务操作Google Play Protect开关页面与系统设置安全页，拦截跨包自定义`A11Y_REBIND`广播与本地`self_adb`重绑命令；SG应在静态扫描中标记同时具备Overlay引导与Play Protect路径遍历特征的模块化Dropper；3B Agent需对引导跳转无障碍设置页的新装应用即时弹窗阻断。

## 5. 一手验证来源

- [Bazuka: The Fraud Framework That Can Do It All - ThreatFabric](https://www.threatfabric.com/blogs/bazuka-the-fraud-framework-that-can-do-it-all)
