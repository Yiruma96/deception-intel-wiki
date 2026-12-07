# [事件] Android官方Implicit Intent Hijacking隐式意图劫持风险手册（2026-10更新）：setPackage显式限定阻断跨应用截获会话令牌与可变意图

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2026-10
- **§0 准入自检**：Android官方安全风险手册Implicit intent hijacking（2026-10-23更新）揭示未通过setPackage()显式限定的隐式Intent可被恶意应用注册同名Intent Filter中途截获，导致会话令牌、PII或可变PendingIntent泄露并被用于弹出仿冒选择器界面诱导用户误选恶意App。

## 1. 机制与诱骗面综述

依据Android Developers官方《Implicit intent hijacking》规范（2026-10-23更新，对应OWASP `MASVS-PLATFORM`）：当应用发起未指定完整组件名或包名的隐式Intent（尤其携带会话URL令牌、文档URI或可变`PendingIntent`）时，同机任何恶意应用只要在清单中注册匹配的`<intent-filter>`即可强行插入系统选择器甚至直接截获该意图，进而窃取敏感数据或篡改可变对象触发未导出组件。在野钓鱼与仿冒App常刻意注册与银行登录回调、文档打开、系统设置相关的宽泛Intent Filter，并在系统“选择打开方式”弹窗中伪装成高仿真图标与名称（如“安全浏览器/系统文档查看器”），诱导受害者勾选“始终”从而永久劫持后续所有同类跳转。

## 2. 端侧四阶段交互链

1. 恶意App在`AndroidManifest.xml`中注册与常见文档、OAuth登录回调或安全验证相匹配的隐式`<intent-filter>`，并将应用名与图标伪装为系统组件 → 2. 当合法应用未调用`setPackage()`而发出携带会话令牌或敏感参数的隐式Intent时，系统弹出“使用以下应用打开”选择器 → 3. 受害者看到伪装为“系统安全查看器”的恶意项，误点并勾选“始终”将其设为默认处理程序 → 4. 恶意App顺理成章截获会话令牌与敏感extras参数，或借机展示高仿认证弹窗进一步套取密码与高危权限

## 3. 核心要点提炼

> 未显式调用`setPackage()`的隐式Intent不仅导致跨应用令牌截获，更会催生“系统打开方式选择器仿冒项诱导勾选始终”的隐蔽UI劫持链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态审计中要求敏感Intent全部通过`setPackage()`显式指定目标包名，同时对抢注大量非本业务宽泛`<intent-filter>`且图标名称仿冒系统组件的新装APK标高危；3B Agent应对系统选择器中突然出现的陌生“系统安全查看器/默认验证器”给出仿冒预警。

## 5. 一手验证来源

- [Implicit intent hijacking | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/implicit-intent-hijacking)
