# [事件] 路由器DNS投毒在东亚弹出伪系统通知诱导下载假Facebook与Chrome版AndroidOS_XLoader：激活设备管理员隐藏图标窃密案

* **攻击类型**：网络层 DNS 劫持与伪更新诱导 · 银行木马设备管理员自保护与凭据窃密
* **活跃时间与地区**：2018 年 3 月初起持续监测（Trend Micro 于 2018 年 4 月 20 日披露）· 日本、韩国、中国大陆、中国台湾及中国香港 · 报告共披露 23 个关联恶意样本变体
* **涉事软件与样本**：恶意家族 `ANDROIDOS_XLOADER.HRX`（XLoader 间谍软件与银行木马，未出现于 Google Play）；高度仿冒 `Chrome` 与 `Facebook` 应用名称及图标，采用随机化包名（如 `fddf.tre.hjgdsgkh`、`fghdf.rtghj.hjkh`、`ghd.et.hds`、`gfhd.rewq.cvxbdf`、`gfdg.qwe.gsdg`、`jfgh.rtw.ghm`、`gwer.dfdf.cxv`、`ertt.fgh.nfg`、`dfg67.as44f.cvx87df`、`tryrt.sdf.bfd`、`trghj.asdf.cvxebdf`，完整 23 组 SHA-256 哈希载于原报告 IOC 节）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：路由器 DNS 投毒与无线网络流量劫持

* **行为序列与强迫交互**：
  1. 攻击者疑似通过暴力破解或字典攻击入侵家用或小型办公路由器，篡改其 DNS 配置实施缓存投毒/DNS 欺骗。
  2. 当连接该受控 Wi-Fi 的 Android 设备正常访问网页时，网络流量被劫持重定向至攻击者指定的污染域名（设备使用移动蜂窝数据时不会触发恶意下载）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：XLoader 借路由器 DNS 投毒弹出伪告警、诱装假冒应用并连通 C2 窃密的完整感染链](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7659c7b44d_4b427025.png)

#### 阶段 2：污染域名弹出伪更新告警诱装高仿应用

* **行为序列与强迫交互**：
  1. 被劫持的网页在受害者浏览器中弹出伪造的更新提示弹窗，以提升安全性与流畅度为名催促用户点击确认并下载安装扩展包。
  2. 落地安装的恶意 APK 在桌面呈现与正版几乎一致的 `Chrome` 或 `Facebook` 应用图标与标签，降低用户警觉。
* **真实诱骗原话 / 界面文案**：

> **【污染域名浏览器弹窗原文（源自报告实景截图）】**
> * `"Facebook拡張ツールバッグを取付て安全性及び使用流暢性を向上します。"`（安装 Facebook 扩展工具包以提升安全性及使用流畅度。）— 弹窗仅呈现单个 `"OK"` 确认按钮。

![阶段 2 实景（报告原图）：受污染域名弹出的日语伪造 Facebook 扩展工具包安装提示框](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7659c7b44d_7aa66bf3.png)

![阶段 2 实景（报告原图）：Android 桌面红框标注的仿冒 Chrome 与 Facebook 恶意应用图标](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7659c7b44d_7275c0be.png)

#### 阶段 3：诱骗激活设备管理员与隐藏图标驻留

* **行为序列与强迫交互**：
  1. 恶意应用启动后加载解密后的核心载荷，并立即向受害者索取设备管理员（Device Administrator）权限以构建防卸载自保护屏障。
  2. 一旦用户批准授权，木马随即从系统启动器隐藏自身桌面图标，转入后台服务持续运行，同时阻断受害者打开系统设置页面或韩国本地知名杀毒软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地多语种钓鱼覆盖与金融数据窃取

* **行为序列与强迫交互**：
  1. 木马在受感染设备本地架设临时 HTTP 服务，监听亮屏、应用安装等系统事件并按设备系统语言弹出内置的韩、日、中、英四语种全屏钓鱼页，窃取网银及游戏账号凭据（重点瞄准韩国银行及游戏厂商）。
  2. 持续窃取短信、秘密录制通话、搜集本机及 SIM 卡联系人、提取已安装应用清单及 `NPKI` 金融交易证书目录，并支持按远程指令代发短信/彩信、拨打电话、切换静音及静默启动或替换其他恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密 DEX 反射加载与自保护**：主程序从 `Assets/db` 解密释放 `test.dex`，获取设备管理员权限并隐藏启动器图标后，通过后台服务以 Java 反射机制调用 `com.Loader.start` 拉起主恶意模块。
* **事件驱动触发与本地钓鱼服务**：动态注册覆盖短信、网络连接、屏幕亮灭及应用增删的系统广播监听器；在端侧构建简易 HTTP 服务及全屏悬浮窗渲染多语种钓鱼页面，并具备禁用设置入口与特定杀软的对抗能力。
* **隐蔽 C2 解析与 WebSocket 通信**：按地区区分远程控制服务器，将真实 C2 地址隐藏于三个网页中动态解析；采用 `ws`/`wss` WebSocket 协议维持持久双向通道，并结合 MessagePack 序列化封装高速回传窃取数据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [XLoader Android Spyware & Banking Trojan Distributed via Router DNS Spoofing Impersonating Chrome & Facebook - Trend Micro](https://www.trendmicro.com/ru_ru/research/18/d/xloader-android-spyware-and-banking-trojan-distributed-via-dns-spoofing.html)
