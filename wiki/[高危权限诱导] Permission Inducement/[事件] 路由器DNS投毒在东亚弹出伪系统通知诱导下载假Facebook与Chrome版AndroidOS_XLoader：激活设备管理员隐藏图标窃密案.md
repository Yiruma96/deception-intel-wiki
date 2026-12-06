---
title: "[事件] 路由器DNS投毒在东亚弹出伪系统通知诱导下载假Facebook与Chrome版AndroidOS_XLoader：激活设备管理员隐藏图标窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本、韩国、中国台湾及香港"
date: "2018-04"
hop: "Hop-109A"
ui_self_check: "连接被篡改DNS的家用Wi-Fi后浏览器弹出“Chrome/Facebook需要紧急安全更新”通知提示，下载安装后首屏索要设备管理员权限，一点激活桌面图标瞬间消失转入后台窃密。"
---

# [事件] 路由器DNS投毒在东亚弹出伪系统通知诱导下载假Facebook与Chrome版AndroidOS_XLoader：激活设备管理员隐藏图标窃密案

## 0. §四.4 界面诱骗一句话自检
> 连接被篡改DNS的家用Wi-Fi后浏览器弹出“Chrome/Facebook需要紧急安全更新”通知提示，下载安装后首屏索要设备管理员权限，一点激活桌面图标瞬间消失转入后台窃密。

## 1. 事件摘要与核心载体
Trend Micro 披露针对日本、韩国、中国大陆及台港地区的大规模路由器 DNS 劫持投递行动 `ANDROIDOS_XLoader.HRX`。攻击者入侵家用或小型办公路由器篡改 DNS 配置，将正常网页访问劫持至受控域名并向安卓终端弹出逼真的更新告警通知，催促下载高仿 `Facebook` 或 `Google Chrome` 图标的恶意 APK；安装启动后，主程序从 `Assets/db` 解密释放 `test.dex`，立即向受害者请求设备管理员（`Device Administrator`）权限以构建自保护防卸载屏障，一旦获批便从桌面启动器隐藏自身图标，通过 Java 反射调用 `com.Loader.start` 常驻后台窃取金融与个人身份信息、拦截代发短信并静默下发后续恶意模块。

## 2. 端侧交互行为链（4 阶段）
1. **L0 路由器DNS劫持弹出伪浏览器/社交更新通知**：连接被篡改 DNS 的无线网络时，网页重定向并弹出“您的 Chrome / Facebook 版本过旧存在风险，请立即更新”诱导下载。
2. **L1 高仿Chrome/Facebook安装包请求管理员**：安装与正版图标名称一致的 APK，首次打开即弹出系统设备管理员激活界面，谎称用于账号安全保护。
3. **L2 激活即隐藏图标与反射加载加密DEX**：用户点击激活后，木马立即隐藏桌面图标，利用反射机制在内存中解密拉起 `Assets/db`（`test.dex`）核心载荷。
4. **L4 防卸载驻留与金融短信全接管**：凭设备管理员权限抵御常规卸载，持续监听系统广播、窃取网银身份凭据并操控设备向外群发钓鱼短信。

## 3. 权威披露原话与界面诱骗信号
> 该行动将网络层路由器 DNS 投毒与端侧界面诱导无缝衔接：先借伪造网页告警诱装高仿 Chrome/Facebook 应用，再靠设备管理员授权与图标隐藏组合拳实现难以手动清除的持久窃密。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：拦截包名/签名非官方却冒用 `Chrome`/`Facebook` 名称图标、内含加密 `Assets` DEX 反射加载器且申请 `BIND_DEVICE_ADMIN` 的仿冒包。
- **page-tagger（页面打标）**：识别连接公共或家用 Wi-Fi 后网页突然全屏弹出要求直接下载 `.apk` 更新系统浏览器的 DNS 劫持诱导页。
- **HSDR + 3B Agent**：监控新装应用在获得设备管理员权限后 `10` 秒内调用 `setComponentEnabledSetting` 禁用自身启动图标的行为，立即告警并冻结其管理员状态。

## 5. 权威一手信源
- [XLoader Android Spyware & Banking Trojan Distributed via Router DNS Spoofing Impersonating Chrome & Facebook - Trend Micro](https://www.trendmicro.com/ru_ru/research/18/d/xloader-android-spyware-and-banking-trojan-distributed-via-dns-spoofing.html)
