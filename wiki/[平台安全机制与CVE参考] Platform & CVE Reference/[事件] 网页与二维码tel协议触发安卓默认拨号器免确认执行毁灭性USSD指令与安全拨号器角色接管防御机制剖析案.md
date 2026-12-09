# [事件] 网页与二维码tel协议触发安卓默认拨号器免确认执行毁灭性USSD指令与安全拨号器角色接管防御机制剖析案

* **攻击类型**：高危权限与默认角色滥用 · 跨应用 `tel:` URI 协议穿透触发免确认 USSD 指令执行（含默认拨号器角色接管拦截机制）
* **活跃时间与地区**：2012 年 9 月—10 月（2012 年 9 月阿根廷布宜诺斯艾利斯 Ekoparty 2012 大会首次公开演示；HKCERT 于 2012 年 9 月 28 日发布警报，ESET 于 2012 年 10 月 1 日发布防护方案） · 全球受影响 Android 终端 · HKCERT 实测确认至少 3 款测试机型受影响（波及 Android 2.3.6/2.3.7 及部分 Android 4.0 及以下版本）
* **涉事软件与样本**：受影响组件为部分厂商定制的 Android 默认拨号器（Default Dialer）；HKCERT 实测受影响机型包括 Samsung Galaxy W（Android 2.3.6）、Samsung Galaxy Y（Android 2.3.6）及搭载自定义固件 CM7 的 Android 2.3.7 设备；防御侧涉及 Google Play 第三方安全拨号组件 `Dialer One`（开发者 Yermek Zhumagulov）与 `ESET USSD Control`（ESET 移动应用部门，配测试页 `http://www.eset.com/tools/ussdtest`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部入口投递与 URI 引流

* **行为序列与强迫交互**：
  1. 柏林工业大学电信安全部门研究员 Ravishankar Borgaonkar 于 Ekoparty 2012 披露该攻击模型：攻击者无需诱导受害者安装恶意应用，只需借助被入侵网站、特制网页、二维码海报、近场 NFC 标签或 WAP Push 短信作为投递载体。
  2. 上述载体内置携带破坏性 USSD 控制指令的 `tel:` 协议链接（或指向包含隐藏内联框架的恶意网页），当受害者浏览网页、扫码或触碰 NFC 标签时即触发链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：跨应用协议解析与自动跳转

* **行为序列与强迫交互**：
  1. Android 手机浏览器在加载网页内联框架，或二维码/NFC 读取器在开启“自动打开网页/自动拨号”选项后，自动解析并分发该 `tel:` 协议请求。
  2. 系统将包含 USSD 控制序列的 `tel:` 请求直接移交至当前默认的系统拨号器（Default Dialer）处理，全程不经过额外安全拦截提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：默认拨号器免确认执行毁灭性指令

* **行为序列与强迫交互**：
  1. 正常情况下，已修复的拨号器应当忽略或拒绝外部应用传入的 USSD 代码，仅展示普通电话号码供用户确认。
  2. 存在缺陷的厂商默认拨号器未过滤外部来源的 USSD 序列，在无需用户点击拨号确认键的情况下直接向设备底层或运营商网络执行指令。
  3. 该缺陷可被远程滥用于触发厂商专属恢复出厂擦除指令（造成整机数据永久清除）、破坏 SIM 卡数据，或篡改呼叫转移等电信服务配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：默认拨号器角色接管与前置清洗防御

* **行为序列与强迫交互**：
  1. 在无法即时获得厂商固件补丁的场景下，HKCERT 与 ESET 均提出了基于 Android 默认操作选择器（Default Handler）的角色接管缓解机制：安装可忽略或校验 USSD 代码的第三方拨号组件（如 `Dialer One` 或 `ESET USSD Control`）。
  2. 用户通过扫描无害 IMEI 检测二维码或访问 ESET 检测页面触发 `tel:` 协议选择器，在系统弹窗中勾选默认使用该应用完成此类操作，从而将 `tel:` 路由入口从原厂脆弱拨号器转移至防护组件。
  3. 接管完成后，`ESET USSD Control` 在指令送达真实拨号器前进行本地扫描（不存储电话号码），发现高危 USSD 控制码时弹出告警窗口并阻断执行；同时 HKCERT 建议关闭二维码扫描器、NFC 与 WAP Push 短信的自动打开与自动拨号功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dialer Vulnerability in Android Phones Executing USSD Codes via Web, QR & NFC tel: URIs - HKCERT](https://www.hkcert.org/blog/dialer-vulnerability-exists-in-some-android-phones-could-lead-to-data-damage)
  * [Android USSD Vulnerability Protection by Setting USSD Control as Default Dialer - ESET](https://www.eset.com/blog/en/free-android-ussd-vulnerability-protection-from-eset-now-on-google-play)
