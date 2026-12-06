---
sha256: 75cc07a1af57d9d2a9a06840a25d1b9b368b1ddd57d98bac9a5a5f2f4d0d931d
family: "GodFather"
package: "com.alphainventor.filemanager / com.motivities.grubroot"
app_name: "Şarkı Evreni (LRM不可见字符混淆) / 空标签Settings"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装应用名逐字插入不可见 LRM 方向符（U+200E）或直接留空伪装为「Ayarlar（设置）」的 GodFather 木马后，被诱导开启冒充 Viber 的全权无障碍服务并利用会话安装器绕受限设置，随后遭遇高仿银行覆盖层与锁屏/录屏劫持。"
---

# [深度样本剖析] GodFather 双在野样本（`com.alphainventor.filemanager` `75cc07a1` × `com.motivities.grubroot` `a6ed100a` · `U+200E` 不可见方向符混淆、空桌面标签与 `TYPE_ACCESSIBILITY_OVERLAY` 实证）

> **§4.4 界面诱骗一句话自检**：两份实测 `GodFather` 银行木马分别采用 **① 逐字插入不可见左到右方向控制符 `U+200E` + 不间断空格 `U+00A0`（`'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`）并借用正版文件管理器包名与 AOSP 测试密钥**、**② 桌面显示名留空（`app_name=""`）而内部弹窗冒充土耳其语 `Ayarlar（设置）` 与 `İzin Ver（允许）`** 两种高隐蔽伪装，诱导受害者开启全事件无障碍服务（`com.viber.voip.InputService`），随后利用 `TYPE_ACCESSIBILITY_OVERLAY` 无须额外悬浮窗权限即可在银行应用上方叠加高仿密码覆盖层并结合 `MediaProjection` 录屏盗刷。

## 一、双样本实测技术取证对照

| 维度 | 样本 1：`75cc07a1af57`（LRM 字符混淆 + 冒充 Viber 服务） | 样本 2：`a6ed100ae42e`（空桌面标签 + 土耳其语假设置） |
| :--- | :--- | :--- |
| **包名 / SDK** | `com.alphainventor.filemanager`（冒用知名文件管理器包名）/ `targetSdk=31` | `com.motivities.grubroot`（随机词组包名）/ `targetSdk=33` |
| **显示名混淆铁证** | **`'Ş\u200ea\u200er\u200ek\u200eı\xa0E\u200ev\u200er\u200ee\u200en\u200ei'`**（插入 9 个 `U+200E` LRM 控制符 + `U+00A0` 混淆“Şarkı Evreni”） | **`app_name = ''`**（空字符串隐藏桌面标签），但 `strings.xml` 中 `appname` 写为 **`Settings` / `tr: Ayarlar`**，`allow` 写为 **`İzin Ver`** |
| **签名证书** | **AOSP 公开测试密钥 `android@android.com`（`2008-04-15`）** | 随机英语词汇伪造证书 `CN=drolls, O=Bedlingtonshire, ST=trampage`（`2024-07-11`） |
| **无障碍服务名** | **`com.viber.voip.InputService`**（故意冒充正版 Viber 通讯软件类名！） | `com.motivities.grubroot.tatouays` |
| **DEX 实测交互 API** | **10 项全齐**：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`PackageInstaller$Session`、**`TYPE_ACCESSIBILITY_OVERLAY`** | 8 项核心 API（含 `dispatchGesture`、`KeyguardManager`、`PackageInstaller$Session`、**`TYPE_ACCESSIBILITY_OVERLAY`**） |

## 二、绕过传统悬浮窗权限的 `TYPE_ACCESSIBILITY_OVERLAY` 密码覆盖机制

两份实测样本的无障碍配置（`res/xml/serviceconfig.xml` & `res/xml/preferences.xml`）高度同源：
```xml
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="50"
    android:accessibilityFlags="0x00000001"
    android:canRetrieveWindowContent="true"
    android:canRequestEnhancedWebAccessibility="true"
    android:canPerformGestures="true" />
```
- **关键对抗点——`TYPE_ACCESSIBILITY_OVERLAY` 绕过 `SYSTEM_ALERT_WINDOW`**：传统银行木马必须单独诱导用户去设置里开启“显示在其他应用上层（悬浮窗）”权限；而 `GodFather` 拿到无障碍后直接调用窗口类型 **`TYPE_ACCESSIBILITY_OVERLAY`**，**无需再申请 `SYSTEM_ALERT_WINDOW` 权限**即可在正版银行、加密钱包（及后续 2025 虚拟化宿主版）上方直接叠放全屏假密码框与黑屏遮罩，大幅缩短了诱导步骤！

## 三、端侧检测智能体落地判据

- **Unicode 清洗升级（不仅清 `U+200B`，必清全部 `Cf` 类方向控制符）**：实测 `GodFather` 使用 **`U+200E`（LRM）**，与 `Mamont` 的 `U+200B`（ZWSP）同属 Unicode `Cf`（Format）类不可见字符；SG 与 `page-tagger` 文本归一化层须统一剥离全部 `unicodedata.category(ch) == 'Cf'` 字符并单独将“`Cf` 字符数 > 0 或 `app_name` 为空串”作为高危对抗特征。
- **监控 `TYPE_ACCESSIBILITY_OVERLAY` 敏感页覆写（HSDR）**：凡在金融/钱包/锁屏界面激活期间，由非系统无障碍服务创建 `TYPE_ACCESSIBILITY_OVERLAY` 窗口（特别是含输入框或全屏遮挡），立即触发一级覆盖层劫持阻断。
