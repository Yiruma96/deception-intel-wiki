---
sha256: fb61404d33ac3fb9f78852bb75a513b34f56b494e22b44406e8c81503516d0c9
family: "Hydra"
package: "com.bafraawva.tosljjouv"
app_name: "Play Store"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装伪装为「Play Store」的 Hydra 银行木马后，被诱导开启具备全量事件与硬件按键过滤（canRequestFilterKeyEvents）的无障碍服务，同时该包注册了集齐锁屏、改密、擦除数据等全部 6 项破坏性策略的设备管理器（A3）以实现强防卸载与勒索锁机。"
---

# [深度样本剖析] Hydra / Play Store（`com.bafraawva.tosljjouv` · `fb61404d33ac` · 全部 6 项破坏性 `DeviceAdmin` 策略 × 按键过滤无障碍与中文噪声混淆实证）

> **§4.4 界面诱骗一句话自检**：受害者通过钓鱼页安装冒充 `Play Store` 的 `Hydra` 银行木马（`com.bafraawva.tosljjouv`）后，被诱导开启 `InjAccessibilityService`（`notificationTimeout="1"` 且勾选 `canRequestFilterKeyEvents="true"`）与涵盖 `<wipe-data/>`/`<reset-password/>`/`<force-lock/>` 全部 6 项特权的 `DeviceAdminReceiver`，随后遭遇银行覆盖层窃密、通知栏验证码截流及抗卸载锁机。

## 一、基础身份与三合一高危配置

- **SHA-256**：`fb61404d33ac3fb9f78852bb75a513b34f56b494e22b44406e8c81503516d0c9`（盘活未挂载在野实测包）
- **包名 / 显示名**：`com.bafraawva.tosljjouv` / `Play Store`（故意将 `targetSdk` 设为 `29` 以规避 Android 11+ 存储与权限限制）
- **核心特权组件**：
  - `AccessibilityService`：`com.bafraawva.tosljjouv.bot.components.injects.system.InjAccessibilityService`（类名直白暴露 `bot.components.injects` 银行注入框架架构！）
  - `DeviceAdminReceiver`：`com.bafraawva.tosljjouv.bot.HelperAdmin`
- **DEX 行为特征**：`DexClassLoader`、`KeyguardManager`、`ACTION_NOTIFICATION_LISTENER_SETTINGS`（通知监听跳转）。
- **中文无关业务资产填充反分类**：`assets/ai_config.txt` 塞入简体中文 OCR 翻译配置（`"拍照转文字"` / `"拍照翻译"` / `"对话翻译"`），`assets/code.json` 塞入带中文拼音的国家区号表（`"安哥拉"`, `"pinyin": ["an","ge","la"]`），与欧洲 `Hydra` 业务完全无关，典型资产噪声稀释对抗。

## 二、实测 XML 配置剖析（A1 极限采集 + A3 全满破坏性设备管理器）

```xml
<!-- res/xml/dqsoiogzfovhop.xml -->
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="1"
    android:accessibilityFlags="0x00000034"
    android:canRetrieveWindowContent="true"
    android:canRequestFilterKeyEvents="true"
    android:canPerformGestures="true" />

<!-- res/xml/viazkqgucggvmr.xml (A3 设备管理器全满 6 项高危策略！) -->
<device-admin>
  <uses-policies>
    <encrypted-storage/>
    <reset-password/>
    <force-lock/>
    <limit-password/>
    <watch-login/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```
- **亮点实证（A3 设备管理器缺口标杆）**：常规 MDM 或企业邮箱之外，**普通个人应用或假冒 `Play Store` 绝无任何理由同时声明 `<reset-password/>` + `<wipe-data/>` + `<force-lock/>` + `<watch-login/>` 全部 6 项设备管理员策略**！叠加 `canRequestFilterKeyEvents="true"`（直接拦截物理/软键盘输入流）与 `notificationTimeout="1"`（1 毫秒极速回传），构成极端高危的端侧控机能力组合。

## 三、端侧检测智能体落地判据

- **A3 设备管理器策略组合红线（SG + HSDR 零误报判据）**：非企业托管 MDM 应用（且伪装名 `Play Store` 与随机包名 `com.bafraawva.tosljjouv` 严重冲突）在 `device-admin` XML 中同时声明 `wipe-data` + `reset-password` + `force-lock`，叠加 `AccessibilityService (canRequestFilterKeyEvents=true)`，静态与首次触发 `ACTION_ADD_DEVICE_ADMIN` 弹窗时均可零误报阻断。
