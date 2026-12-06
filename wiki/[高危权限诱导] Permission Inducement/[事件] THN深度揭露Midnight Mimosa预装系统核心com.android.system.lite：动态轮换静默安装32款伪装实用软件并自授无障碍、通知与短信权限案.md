---
title: "[事件] THN深度揭露Midnight Mimosa预装系统核心com.android.system.lite：动态轮换静默安装32款伪装实用软件并自授无障碍、通知与短信权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-113A"
ui_self_check: "廉价联发科平台安卓手机出厂固件预埋系统级核心com.android.system.lite，开机即静默替用户安装并轮换32款天气、锁屏与OCR伪装应用，同时绕过用户弹窗直接为自身与同伙包授予无障碍、通知监听与短信全权。"
---

# [事件] THN深度揭露Midnight Mimosa预装系统核心com.android.system.lite：动态轮换静默安装32款伪装实用软件并自授无障碍、通知与短信权限案

## 0. §四.4 界面诱骗一句话自检
> 廉价联发科平台安卓手机出厂固件预埋系统级核心com.android.system.lite，开机即静默替用户安装并轮换32款天气、锁屏与OCR伪装应用，同时绕过用户弹窗直接为自身与同伙包授予无障碍、通知监听与短信全权。

## 1. 事件摘要与核心载体
The Hacker News 援引 Bitdefender 调查，深度披露了针对多品牌低价 MediaTek 平台安卓智能手机的固件级恶意框架 `Midnight Mimosa` 的系统权限滥用与界面伪装机制。预装于系统分区的核心包 `com.android.system.lite`（具备不可卸载的系统级特权）拉取远程配置后，动态静默安装并轮换至少 **`32` 款外观正常的伪装实用应用**（涵盖天气、应用锁、笔记与 OCR 识别等，且有 `13` 款在 Google Play 同步与同一 C2 通信）；核心模块直接越权为自身及下发载荷**自授无障碍服务、通知访问权与短信读写权限**，随后由这些伪装应用借助正规广告 SDK 在用户当前界面上方铺设**不可见透明覆盖层窗口（Invisible Window）**疯狂制造欺诈广告展示与点击，并同步将设备编入商业住宅代理僵尸网络。

## 2. 端侧交互行为链（4 阶段）
1. **L0 低价MediaTek安卓机固件预埋系统核心**：出厂固件内置高权限系统组件 `com.android.system.lite`，普通用户无法从桌面卸载。
2. **L1 越权免弹窗自授无障碍、通知与短信权限**：系统级核心根据云端配置为自身及任意指定 APK 直接授予无障碍、通知监听与短信权限，完全跳过界面同意框。
3. **L3 轮换静默安装32款伪装工具与不可见覆盖层刷量**：动态下载伪装天气/笔记/应用锁的投放包，在正常应用上方挂载透明窗口加载正规广告 SDK 刷取虚假曝光与点击。
4. **L4 同步挂载住宅代理模块双重变现**：在广告欺诈之外同步激活代理中继组件，将受害者手机网络流量对外出租。

## 3. 权威披露原话与界面诱骗信号
> 调查指出，Midnight Mimosa 最具颠覆性的特点在于职责拆分：预装系统核心负责静默装卸与免弹窗自授无障碍、通知和短信权限，而真正赚钱的则是由其轮换下发的 32 款伪装实用软件与透明广告覆盖层。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在设备固件合规审计中重点排查伪系统包名（`com.android.system.lite` 等）调用 `pm grant` / 隐藏安装 API 为外部非 OEM 签名应用授予无障碍与通知权限的行为。
- **HSDR（高敏行为识别）**：检测未经用户触摸操作而在 `Settings.Secure` 中新增无障碍或通知监听条目的系统级越权突变，以及正常前台应用上方挂载零透明度广告 `WebView` 窗口。
- **3B Agent**：对检测到不可卸载预装恶意系统核心且持续后台静默装包的低价非认证终端，明确提醒切勿在该机上登录银行与支付账户。

## 5. 权威一手信源
- [Low-Cost Android Phones Ship With Preinstalled Midnight Mimosa Silently Installing 32+ Disguised Apps & Self-Granting Accessibility/Notifications - The Hacker News](https://thehackernews.com/2026/10/low-cost-android-phones-ship-with.html)
