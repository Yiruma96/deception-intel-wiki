# [事件] ThreatFabric披露StreamRat安卓银行木马（2026-09）：借Meta与TikTok广告投放诱骗无障碍全设备接管链

* **攻击类型**：高危权限诱导 / Android 银行木马与全设备接管（DTO）攻击（涉及社媒付费广告引流、投放器劫持默认桌面与伪 VPN 断网规避云查杀、无障碍及录屏接管与覆盖层窃密）
* **活跃时间与地区**：2026年6月11日至7月3日投放主波 Meta 广告，7月下旬发现 `"Steamtv Esp"`（`Streamtv Esp`）钓鱼战役，2026年9月2日公开披露 · 主要针对西班牙及西语安卓用户 · 单波 Meta 广告触达欧盟约 570,950 名潜在受害者（以西班牙受众为主）；同一幕后团伙另曾使用 `GodFather` 与 `Mirax` 金融木马
* **涉事软件与样本**：恶意家族 `StreamRat`（`StreamRat.A`，按恶意软件即服务 MaaS 模式架构开发）；相关钓鱼域名 `streamtv-es.com/index4`（部分投放载荷托管于曾分发 `Mirax` 的同一 GitHub 账号）；披露样本与基础设施如下：
  * 投放器（Dropper）：伪装应用名 `StrεαmTV Pro`，包名 `io.base.one887`（SHA-256: `e0714788b4e2518b0d9d4cbf18c7217bb97718e01689d77338f1cc4a230fcb6c`）
  * 主载荷（Payload）：伪装应用名 `Sistema de vídeo`，包名 `io.meat.hint`（SHA-256: `ba83cc3c9535690191018edf73ca5c6001609df9919462796aa2e551f142e4d3`）
  * C2 服务器：`45.147.28[.]59`、`193.32.2[.]245`
  * 核心滥用权限：默认桌面应用（Default Home Launcher）、`VpnService` 本地 VPN 通道、`REQUEST_INSTALL_PACKAGES`、`AccessibilityService`（无障碍服务）、`MediaProjection` 录屏及悬浮窗覆盖权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Meta 与 TikTok 付费流媒体广告定向引流

* **行为序列与强迫交互**：
  1. 攻击者搭建免费影视流媒体钓鱼站，并在 Meta（Facebook、Instagram 等）及 TikTok 平台购买付费广告推广 `"Streamtv Esp"`（广告库编号 `2130263344217156`）。
  2. 仅 2026年6月11日至7月3日期间，该广告即触达约 570,950 名欧盟账号（绝大部分位于西班牙），借热门影视封面与免费观看诱饵吸引用户点击跳转至外部钓鱼落地页。
* **真实诱骗原话 / 界面文案**：

> **【Meta 付费广告投放文案（报告实景截图原文）】**
> * 西班牙语原话：`"Streamtv Esp"` / `"Descarga la app y empieza hoy."`（立即下载应用，今天就开始体验。）

![阶段 1 实景（报告原图）：StreamRat 在 Meta 广告库中的西语推广活动记录，触达 570,950 名欧盟用户](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-093b2b1a1a_20ab14a8.png)

#### 阶段 2：分环境识别钓鱼页与六步侧载图文引导

* **行为序列与强迫交互**：
  1. 受害者进入钓鱼页面 `streamtv-es.com/index4` 后，页面脚本先检测终端操作系统：若非 Android 则报错并隐藏下载按钮；确认为 Android 后展示集成 Prime Video、Disney+、Netflix、DAZN、Sky Sport 等标志的虚假下载界面。
  2. 点击下载按钮后，页面跳转到 `r1edmi.html` 并向攻击者 Telegram 后端发送即时通知；该页自动识别来源宿主（Instagram、TikTok、Facebook 或独立浏览器），按不同入口展示定制化安装步骤（默认呈现 Chrome 六步操作教程），手把手诱导受害者放行未知来源安装并授予无障碍服务权限，同时动态拉取下载链接触发浏览器下载 `app.apk`。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页诱导下载文案（报告实景截图原文）】**
> * 西班牙语原话：`"StreamTV — Películas y series en Android"`（StreamTV — 安卓端电影与剧集）/ `"DESCARGA OFICIAL — Instala StreamTV y disfruta contenido ilimitado."`（官方下载 — 安装 StreamTV，畅享无限内容。）/ `"Películas, series y TV en vivo con un diseño rápido, ligero y oscuro."`（快速、轻量、深色界面的电影、剧集与直播电视。）/ `"Descargar StreamTV"`（下载 StreamTV）/ `"SERVICIOS INTEGRADOS"`（集成服务）

![阶段 2 实景（报告原图）：StreamRat 仿冒 StreamTV 的移动端钓鱼下载落地页 streamtv-es.com/index4](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-093b2b1a1a_1fa04756.png)

#### 阶段 3：投放器劫持默认桌面、伪 VPN 断网拆盾与会话安装

* **行为序列与强迫交互**：
  1. 受害者安装启动投放器 `StrεαmTV Pro` 后，应用内嵌的 Web 流程按序加载 `Set_launcher.html`、`Vpn_required.html` 与 `Index.html`。首先强制要求受害者将投放器设为默认桌面（Default Home），此后受害者一旦按下 Home 键即被强行弹回投放器诱导界面，形成交互闭环。
  2. 在下载最终载荷前，投放器要求创建 VPN 连接；获批后建立一条故意失效的本地黑洞 VPN，将设备所有其他应用的流量导入空通道（仅将投放器自身排除在外），在安装期间临时切断 Google Play Protect 等安全产品的云端查杀与信誉校验。
  3. 随后 `Index.html` 自动将主载荷下载至公共下载目录并命名为 `update_{timestamp}.apk`，申请未知来源安装权限后调用 Android 会话式安装机制部署 `Sistema de vídeo` 并启动；待主载荷成功取得无障碍权限后，投放器关闭黑洞 VPN 并退出默认桌面角色。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：无障碍与录屏接管、动态覆盖层窃密与远控收割

* **行为序列与强迫交互**：
  1. 主载荷启动后立即索取无障碍服务权限；获权后直连硬编码 C2，分块回传设备已安装应用清单，并持续监听前台非系统应用切换，实时向服务器请求下发对应覆盖层配置。
  2. 凭据窃取支持「自动触发覆盖层」与「即时下发覆盖层」两类：当检测到目标金融应用打开时，启动开启 JavaScript 桥接（`saveAndClose`）的 WebView 展示仿冒钓鱼页回传用户输入，并在加载后即时删除本地 HTML 痕迹；远控介入时则按需覆盖占屏约 98% 的全黑屏、仿冒 Android 系统更新界面或自定义 HTML 遮罩，阻断受害者触控同时掩护后台操作。
  3. 远控端支持通过无障碍自动同意 `MediaProjection` 全屏共享系统弹窗（VNC 模式）、每 200ms 静默无障碍截屏（HVNC 模式）以及 UI 节点树文本重构视图，配合窃取的锁屏 PIN/手势远程解锁、防卸载控制及模拟点击滑动完成全设备接管（DTO）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪 VPN 云查杀干扰与交互锁定**：投放器将「默认桌面回环劫持」与「自排除黑洞 VPN」组合使用，既防止用户中途退出授权流程，又在关键落地窗口阻断其他安全应用联网核验（尽管无法彻底绕过 Play Protect 的离线查杀，但可显著削弱云端信誉检测；同时会导致即时通讯软件断网，若涉及实时语音引导则往往需依赖传统蜂窝通话）。
* **去重优化的 WebSocket 远控与多模视图**：基于 WebSocket 构建支持纯文本 JSON 与二进制帧混合传输的类 RPC 协议；VNC/HVNC 画面默认缩至 35% 尺寸并以 40% 质量 WebP 压缩（静态覆盖层启用时切为无损模式），并在图像帧与无障碍 UI 节点树 JSON 序列化两侧均引入 Adler-32 校验去重，大幅降低带宽与服务端开销。
* **多角色 MaaS 后台架构**：逆向还原的管理后台支持 `user`、`supervisor`、`admin` 三级权限分离，集成设备监控、覆盖层与维护遮罩管理、投放器与主载荷生成器及 Telegram 通知配置，显示其按商业化 MaaS 平台设计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Uncovering StreamRat: From Meta Ads to Full Device Takeover - ThreatFabric](https://www.threatfabric.com/blogs/from-meta-ads-to-full-device-takeover-uncovering-streamrat)
