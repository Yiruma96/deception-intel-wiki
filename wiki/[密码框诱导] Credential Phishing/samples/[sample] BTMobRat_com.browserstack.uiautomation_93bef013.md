---
sha256: 93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e
family: "BTMobRat"
package: "com.browserstack.uiautomation / app.logic.system"
app_name: "сіⲛе тѵ (西里尔+科普特异形字) / Cine TV"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装以西里尔与科普特异形字混排伪装为「Cine TV」的极简一阶段 BTMobRat 安装器后，在更新引导下批准安装未知应用并释放二阶段载荷 app.logic.system，随即被诱导开启全事件无障碍与悬浮窗权限并遭银行覆盖层窃密。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\93bef013bd47f5c7\\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip"
sample_on_disk: true
---

# [深度样本剖析] BTMobRat 双阶段载荷（`com.browserstack.uiautomation` `93bef013` × `app.logic.system` `87bb19f1` · 异形字品牌混淆与极简权限分阶段拆解）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/93bef013bd47f5c7/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\93bef013bd47f5c7\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk`)
> - 加密归档包：[93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：`BTMobRat` 将攻击链拆分为一阶段极简 Dropper（`com.browserstack.uiautomation`，`targetSdk=35`，用西里尔与科普特字母将 `Cine TV` 混淆为 `'сіⲛе тѵ'` 且仅申请 `REQUEST_INSTALL_PACKAGES`）与二阶段主控载荷（`app.logic.system`，显示名 `Cine TV`，挂载全事件无障碍、悬浮窗与设备管理器），先借假视频应用更新诱导放行二阶段安装以规避 Android 13–15 受限设置，再接管无障碍并叠加银行/钱包覆盖层。

## 一、双阶段实测样本对照分析

| 对比维度 | 一阶段 Dropper：`93bef013bd47` | 二阶段主木马：`87bb19f159db` |
| :--- | :--- | :--- |
| **包名 / SDK** | `com.browserstack.uiautomation`（冒用知名云测平台包名）/ **`targetSdk=35`** | `app.logic.system`（冒充系统逻辑组件包名）/ `targetSdk=34` |
| **显示名混淆特征** | **`'сіⲛе тѵ'`**（混用西里尔字母 `с/і/е/т` 与科普特字母 `ⲛ/ѵ` 视觉冒充 `Cine TV`） | 还原为清晰拉丁字符 `Cine TV` |
| **签名证书破绽** | 公开 **AOSP 测试密钥** `android@android.com`（`2008-02-29`） | 公开 **AOSP 测试密钥** `android@android.com`（`2008-07-23`） |
| **权限分布策略** | 极简隐匿：仅 `REQUEST_INSTALL_PACKAGES`、`MODIFY_AUDIO_SETTINGS`、`BLUETOOTH_ADMIN`（零无障碍、零悬浮窗！） | 权限集中爆发：`SYSTEM_ALERT_WINDOW`、`CAMERA`、`POST_NOTIFICATIONS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `AccessibilityService` + `DeviceAdmin` |
| **动态加载特征** | `DexClassLoader`、`InMemoryDexClassLoader` | `DexClassLoader`、`InMemoryDexClassLoader` + 大量随机词 `meta-data` 与字符串噪声（`pineconerudandelionhr` 等） |

## 二、二阶段无障碍与设备管理器配置分析（`87bb19f159db`）

在二阶段载荷 `res/xml/hammervizzxgakfqr.xml` 中检出极限全权无障碍配置：
- `android:accessibilityEventTypes="0xFFFFFFFF"` 与 `android:accessibilityFeedbackType="0xFFFFFFFF"`（订阅全部系统界面与反馈事件）；
- `android:notificationTimeout="0"`（零毫秒节流，实时采集全部键击与焦点变更）；
- 同时启用 `canRetrieveWindowContent="true"`、`canRequestTouchExplorationMode="true"`、`canRequestEnhancedWebAccessibility="true"`；
- 并在 `res/xml/dapm.xml` 预置 `device-admin` 组件用于持久化与防卸载对抗。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）防御判据

- **跨文字骨架映射破除异形字伪装（SG + `page-tagger`）**：`'сіⲛе тѵ'` 同时出现西里尔（Cyrillic）与科普特（Coptic）罕见跨文字混排，且与 AOSP 公开测试密钥 `android@android.com` 叠加，端侧静态归一化检测一旦命中“跨文字异形字混排 + 测试私钥签名”，即可一档高置信拦截。
- **单权限高 SDK 侧载安装器门控（HSDR）**：对 `targetSdk >= 34`、非官方应用商店渠道、仅申请 `REQUEST_INSTALL_PACKAGES` 却在冷启动直接弹窗诱导安装第二个 APK（且二阶段请求 `AccessibilityService` + `SYSTEM_ALERT_WINDOW`）的跨包安装链，实施父子包关联阻断。
