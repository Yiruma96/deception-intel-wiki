---
title: "[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚与欧洲"
date: "2024-06"
hop: "Hop-81A"
ui_self_check: "受害者安装伪装成新加坡购物优惠、反诈中心或交友软件的安卓应用后，在多语言定制弹窗与L3分步指引界面诱导下开启系统无障碍服务与后台无限制运行权限。"
---

# [事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装成新加坡购物优惠、反诈中心或交友软件的安卓应用后，在多语言定制弹窗与L3分步指引界面诱导下开启系统无障碍服务与后台无限制运行权限。

## 1. 事件摘要与核心载体
基于SpyMax演进的远控木马伪装东南亚商城、反诈与交友安卓安装包，用无障碍L3多语言分步弹窗诱导开启无障碍、设备管理器与忽略电池优化远控。

## 2. 端侧交互行为链（4 阶段）
1. 社交广告与钓鱼站诱导下载伪装本地优惠商城、反诈或交友的安卓安装包 → 2. 启动后弹出多语言定制对话框与无障碍L3分步模板诱导前往设置开启无障碍服务 → 3. 适配主流厂商系统自动放行后台自启动与忽略电池优化并申请BIND_DEVICE_ADMIN → 4. 记录一次解锁手势后随时自动亮屏解锁手机并远程操控银行应用实时转走资金

## 3. 权威披露原话与界面诱骗信号
> The threat actors would then request the user to download fake Android apps in the pretense of making a payment or making an order.

## 4. 3B Agent 端侧防御与检测要点
识别按手机品牌定制的后台保活与无障碍L3分步引导模板，阻断侧载应用记录锁屏手势与实时远控行为。

## 5. 权威一手信源
- [Craxs Rat, the master tool behind fake app scams and banking fraud | Group-IB Blog](https://www.group-ib.com/blog/craxs-rat-malware/)
- [CraxsRAT: Android Remote Access malware strikes in Malaysia | Group-IB Blog](https://www.group-ib.com/blog/craxs-rat-malaysia/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_SpyMax_2026Nov_6YearCertReuseSahte_60003a31|[sample] Android_SpyMax_2026Nov_6YearCertReuseSahte_60003a31（2026-11-16 跨越六年证书复现实样spymax：2026年在野构建仍沿用2020年土耳其占位证书sahte@gmail.com与默认包名package.name.suffix）]]（`sha256:60003a3160ae` · 本地实样已落盘）
- [[samples/[sample] Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510|[sample] Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510（SpyMax位串开关并发提权实样AppName/Service：伊拉克证书+空说明设备管理器+裸跳无障碍+su提权+spyandroid字符替换）]]（`sha256:7c87a510ff43` · 本地实样已落盘）
- [[samples/[sample] Android_SpyMax_YgdyegObfSDCardLog_66c012f5|[sample] Android_SpyMax_YgdyegObfSDCardLog_66c012f5（SpyMax 57权限静默键录样本：ygdyeg噪点插入还原字符串+后台线程循环跳无障碍并落盘/sdcard）]]（`sha256:66c012f52476` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyMax_LiteralNullLabel_ed96bc77|[sample] Android_SpyMax_LiteralNullLabel_ed96bc77（SpyMax极端命名混淆样本：应用名与无障碍服务名均硬编码为字面量null+空布局透明启动直跳设置）]]（`sha256:ed96bc775074` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyMax_RawStub7Template_cde47bed|[sample] Android_SpyMax_RawStub7Template_cde47bed（29KB未配置地下RAT原始母体SpyMax Stub7：[SPY_MAX_NAME_PATCH]占位符+29权限+动态DEX加载）]]（`sha256:cde47bed5ec8` · 本地实样已落盘）
- [[samples/[sample] Android_SpyMax_BitmaskGP10010Transparent_0b16d4a6|[sample] Android_SpyMax_BitmaskGP10010Transparent_0b16d4a6（SpyMax透明入口位掩码远控：@string/gp=10010驱动无界面死循环跳无障碍并静默装内嵌APK）]]（`sha256:0b16d4a64734` · 本地APK与审计目录已落盘）
- [[[sample] SpyMax_CNCBET4PermDropper_c684dd97]] — 仅申请 **4 项权限**、零无障碍的 SpyMax 一阶段释放器（包名 `com.appd.instll.load`，桌面名 `CNCBET` 冒充线上博彩应用），以双 Launcher 入口配合 `package_installer_session`、`type_accessibility_overlay` 与 `keyguard_pin_check` 投放二阶段远控。
