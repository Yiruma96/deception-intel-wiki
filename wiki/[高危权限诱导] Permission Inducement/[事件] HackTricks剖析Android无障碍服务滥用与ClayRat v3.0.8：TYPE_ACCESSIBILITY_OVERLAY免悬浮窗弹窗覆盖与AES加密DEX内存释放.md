# [事件] HackTricks剖析Android无障碍服务滥用与ClayRat v3.0.8：TYPE_ACCESSIBILITY_OVERLAY免悬浮窗弹窗覆盖与AES加密DEX内存释放

- **追踪批次**：`Hop-163A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：HackTricks移动攻防技术手册《Android Accessibility Service Abuse》系统剖析了无障碍木马无需申请SYSTEM_ALERT_WINDOW弹窗即可直接借TYPE_ACCESSIBILITY_OVERLAY绘制全屏钓鱼遮罩的关键提权捷径，并实证拆解ClayRat v3.0.8从assets/*.dat AES/CBC解密DEX并经DexClassLoader加载的对抗链（A1+A5）。

## 1. 机制与诱骗面综述

依据HackTricks《Android Accessibility Service Abuse》深度技术剖析：现代Android银行木马与RAT（PlayPraetor、SpyNote、BrasDex、SOVA、ToxicPanda、ClayRat等）之所以将`BIND_ACCESSIBILITY_SERVICE`视为头号必争权限，除可捕获全屏UI文本、调用`dispatchGesture`/`performGlobalAction`自动化控屏及代点系统权限确认框外，还存在一项极具隐蔽性的界面叠加捷径——持有无障碍权限的应用可直接创建**`TYPE_ACCESSIBILITY_OVERLAY`**类型的全屏覆盖窗口，**完全绕过单独向用户申请`SYSTEM_ALERT_WINDOW`悬浮窗权限的弹窗步骤**。同时文档剖析了ClayRat v3.0.8加壳Dropper模式：将真实无障碍RAT加密藏于`assets/*.dat`，运行时以硬编码AES/CBC解密至应用私有缓存目录并通过`DexClassLoader`动态加载。

## 2. 端侧四阶段交互链

1. 恶意Dropper将真实无障碍RAT以AES/CBC加密隐藏于`assets/*.dat`逃避应用商店与静态扫描，启动后通过`DexClassLoader`在运行时解密加载 → 2. 木马集中全部社工话术仅诱导受害者开启单一的Android无障碍服务权限，降低多弹窗引发的警觉 → 3. 获权后木马无需再弹窗索要`SYSTEM_ALERT_WINDOW`，直接利用`TYPE_ACCESSIBILITY_OVERLAY`在合法银行App上方绘制全屏遮罩 → 4. 同步借助`dispatchGesture`与`performGlobalAction`静默批复剩余权限并在遮罩掩护下完成实时端侧盗刷

## 3. 核心要点提炼

> `TYPE_ACCESSIBILITY_OVERLAY`使恶意无障碍服务无需申请`SYSTEM_ALERT_WINDOW`即可直接全屏遮罩金融界面，端侧悬浮窗检测必须将`TYPE_ACCESSIBILITY_OVERLAY`纳入与`TYPE_APPLICATION_OVERLAY`同等最高监管。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR在检测金融App前台防覆盖时，必须同时覆盖`TYPE_APPLICATION_OVERLAY`与`TYPE_ACCESSIBILITY_OVERLAY`两类窗口层级；SG应在静态与沙箱动态分析中重点拦截从`assets/*.dat`解密并通过`DexClassLoader`加载含`AccessibilityService`子类的加壳Dropper。

## 5. 一手验证来源

- [Android Accessibility Service Abuse - HackTricks](https://hacktricks.wiki/en/mobile-pentesting/android-app-pentesting/accessibility-services-abuse.html)
