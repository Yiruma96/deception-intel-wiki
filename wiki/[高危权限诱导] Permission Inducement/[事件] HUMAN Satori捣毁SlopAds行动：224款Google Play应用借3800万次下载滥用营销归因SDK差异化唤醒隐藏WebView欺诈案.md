---
title: "[事件] HUMAN Satori捣毁SlopAds行动：224款Google Play应用借3800万次下载滥用营销归因SDK差异化唤醒隐藏WebView欺诈案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（228个国家与地区）"
date: "2025-09"
hop: "Hop-111A"
ui_self_check: "用户点击社媒广告跳转Google Play下载安装合法外观应用后，该应用查询营销归因SDK确认属于“广告引流安装”，随即解密隐写载荷在后台拉起隐藏WebView疯狂模拟点击变现；而商店审核员自然搜索下载时则完全无害。"
---

# [事件] HUMAN Satori捣毁SlopAds行动：224款Google Play应用借3800万次下载滥用营销归因SDK差异化唤醒隐藏WebView欺诈案

## 0. §四.4 界面诱骗一句话自检
> 用户点击社媒广告跳转Google Play下载安装合法外观应用后，该应用查询营销归因SDK确认属于“广告引流安装”，随即解密隐写载荷在后台拉起隐藏WebView疯狂模拟点击变现；而商店审核员自然搜索下载时则完全无害。

## 1. 事件摘要与核心载体
HUMAN Security Satori 威胁情报团队披露并协助 Google 彻底清理了横跨全球 `228` 个国家与地区、涵盖 **`224` 款 Google Play 应用、累计下载量超 `3,800` 万次**、峰值日均制造 **`23` 亿次**欺诈广告竞价请求的大规模隐蔽欺诈网络 `SlopAds`。该行动首创将正规移动营销归因平台（Mobile Marketing Attribution SDK）武器化作为条件触发开关：应用安装后首先查询归因 SDK 判断当前设备是否经由攻击者投放的广告链路“非自然安装（non-organic）”，若为自然搜索下载（包括 Google Play 安全审核人员与自动化沙箱的常规检测），则全程表现清白无害；唯有命中广告引流的真实受害者设备，才会从隐写资源中释放欺诈模块，在屏幕背后创建隐藏 `WebView` 访问黑产变现站点持续模拟点击与后台消耗电量流量。

## 2. 端侧交互行为链（4 阶段）
1. **L0 精准广告引流至Google Play正规上架白壳**：攻击者在主流社交与信息流平台投放广告，引导用户从官方 Google Play 商店下载 224 款实用或娱乐类应用。
2. **L1 查询营销归因SDK实施审核沙箱精准隔离**：启动后调用第三方归因 SDK 判断安装来源，自然安装完全不触发恶意分支以绕过官方上架与复审。
3. **L3 隐写载荷解密并拉起后台隐藏WebView**：确认属于广告点击引流安装后，从图片等隐写载体中解包隐藏欺诈模块并动态创建不可见 `WebView` 窗口。
4. **L4 日均23亿次后台自动点击与广告竞价欺诈**：静默加载黑产受控站点持续点击欺诈广告，窃取广告主预算并严重拖慢用户手机续航与流量。

## 3. 权威披露原话与界面诱骗信号
> Satori 研究团队指出，SlopAds 首次大规模武器化移动营销归因平台作为恶意开关，使自然下载与商店审核看到的始终是干净白包，仅在真实广告受害者端激活隐写载荷与隐藏 WebView 欺诈。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：将“营销归因 SDK 回调分支直接控制加密/隐写资源解包与隐藏 `WebView` 加载”的行为模式列为高危逻辑炸弹特征。
- **HSDR（高敏行为识别）**：在动态安全审核中模拟注入非自然广告归因参数（Referrer/Install Attribution）触发隐藏分支，并拦截不可见/零尺寸 `WebView` 高频自动加载外部广告页与模拟点击。
- **3B Agent**：监测后台应用持续渲染不可见 `WebView` 造成异常耗电与高频短连接请求，自动告警并联动 Play Protect 清理。

## 5. 权威一手信源
- [SlopAds: 224 Google Play Apps (38M Downloads) Abusing Attribution SDKs & Steganography to Run Hidden WebView Fraud - HUMAN Security](https://www.humansecurity.com/learn/blog/slopads-highly-obfuscated-android-malware-scheme-makes-a-mess-of-the-internet-before-satori-cleanup/)
