# [事件] Mantax Otax印尼混合勒索间谍木马经网盘侧载首屏强求设备管理员：实时录屏窃锁屏PIN并弹出交互式敲诈聊天窗案

* **攻击类型**：高危权限诱导 / 混合型移动端勒索与间谍木马（Device Admin & Accessibility Abuse / Hybrid Ransomware & Spyware）
* **活跃时间与地区**：2026 年 9 月由 Zimperium zLabs 披露（相关分析截图时间标为 `2026-09-02`）；主要定向针对印度尼西亚目标（语言特征与受害者文件指向印尼，分析抓包示例可见模拟环境遥测 `country: us`）；存在 v1 与 v2 两代演进版本，后端 Firebase 配置失误曾暴露多台受控设备列表及敲诈对话记录（未披露具体总感染量与赎金总额）。
* **涉事软件与样本**：
  * **恶意家族**：`Mantax Otax`（含 v1 及升级版 v2 独立 APK 样本）
  * **伪装名称与分发载体**：第三方网盘（MediaFire 页面可见文件名 `VoCNewEra`，体积 `6.77MB`）；部分样本仿冒 `Grok` 等合法应用，权限实拍截图显示应用名 `aplikasi bokep`（版本 `1.0`）
  * **C2 与外传通道**：经 GitHub 仓库动态解析活动 C2 域名 `hxxps://apimantax[.]otax[.]fun`（设备注册端点 `<C2>/register`），配合 Firebase 后端中转任务与敲诈聊天（v2 升级为 WebSocket 双向通道）；录屏 MP4 与截图上传至 `Catbox` 托管并回传链接
  * **高危权限与敏感能力**：设备管理员（Device Administrator）、无障碍服务（Accessibility Service）、通知读取权（Notification Access）、悬浮窗权限（Display over other apps）、`MediaProjection` 屏幕录制、前后摄像头静默拍照、短信/联系人/通话记录/位置/存储权限（原文未直接刊出文件哈希，IOC 另见外部仓库链接）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方网盘托管与钓鱼引流侧载

* **行为序列与强迫交互**：
  1. 攻击者通过社交分享链接、即时通讯平台及钓鱼消息分发托管于第三方文件共享平台（如 MediaFire）的独立 APK，规避官方应用商店安全审核并诱导受害者手动侧载安装。
  2. 部分伪装变体冒充 `Grok` 等知名合法应用或成人内容工具以提升点击与下载转化率。
* **真实诱骗原话 / 界面文案**：

> **【第三方网盘下载落地页界面文本（报告图 1）】**
> * `"VoCNewEra"` / `"Download (6.77MB)"` / `"Download too slow? DOWNLOAD FASTER NOW"`（VoCNewEra / 下载 6.77MB / 下载太慢？立即高速下载）
>
> **【原文转述话术】**
> * 攻击者借助共享链接、即时通讯消息与社工诱饵说服目标手动下载并安装第三方网盘中的独立 APK。

![阶段 1 实景（报告原图）：托管于第三方文件分享平台的 VoCNewEra 恶意安装包下载页（6.77MB）](../../../../assets/report_screenshots/p1_perm/zimperium-com-cb076de660_a50ee7b1.png)

#### 阶段 2：安装后首屏索求设备管理员与全套隐私/无障碍权限

* **行为序列与强迫交互**：
  1. 应用安装启动后，立即触发系统级设备管理员（Device Administrator）激活页，获取擦除数据、修改及监控锁屏密码、强制锁屏与禁用摄像头等高危控制能力以防止用户轻易卸载。
  2. 随后连续请求拍照录像、收发查看短信、悬浮窗覆盖（`Display over other apps`），并弹出印尼语自定义弹窗诱导前往系统设置开启无障碍服务（Accessibility）与通知访问权（Notification Access）。
* **真实诱骗原话 / 界面文案**：

> **【应用内印尼语无障碍与通知权限诱导弹窗原文（报告图 2 / `aplikasi bokep`）】**
> * `"Aksesibilitas dan Notifikasi"`（无障碍与通知）
> * `"Untuk pengalaman lengkap, aktifkan: - Layanan Aksesibilitas - Akses Notifikasi"`（为获得完整体验，请启用：- 无障碍服务 - 通知访问权限）
> * `"Setelah diaktifkan, aplikasi akan tetap berjalan."`（启用后，应用将继续运行。）
> * `"NANTI"` / `"BUKA PENGATURAN"`（稍后 / 打开设置）

![阶段 2 实景（报告原图）：aplikasi bokep 连续索取设备管理员、摄像头、短信、悬浮窗及印尼语无障碍/通知授权流程](../../../../assets/report_screenshots/p1_perm/zimperium-com-cb076de660_4d33460d.png)

#### 阶段 3：C2 动态注册、全维度窃密与旧版系统文件加密

* **行为序列与强迫交互**：
  1. 木马从 GitHub 获取最新 C2 域名并缓存后，生成唯一 `device_id` 向 `<C2>/register` 发送 HTTPS POST 请求，上报设备型号、系统版本、国家、运营商及锁屏状态（`lock_pin_set` / `lock_mode`），并接入 Firebase（v1）或 WebSocket（v2）等待指令。
  2. 通过系统级锁屏覆盖伪装页面拦截受害者锁屏 PIN，同时依托 `MediaProjection` 持续截屏、录屏（JPEG/MP4 上传至 Catbox）或 Base64 实时推流，静默调用前后摄像头拍照，并通过无障碍服务模拟点击抓取 WhatsApp/Telegram 消息与短信验证码、联系人、通话记录及位置信息。
  3. 从 C2 拉取按设备 Android ID 定制的加密密钥后，在 Android 9 及更低版本上深度遍历共享外部存储（跳过 `Android/data` 与 `Android/obb`）实施 AES 加密并替换为 `.enc` 后缀，同时覆盖本地图片写入勒索提示；而在 Android 10 及以上设备受 Scoped Storage 分区存储限制，加密范围被局限于应用自身外部目录。
* **真实诱骗原话 / 界面文案**：

> **【本地被篡改图片覆盖写入的勒索提示原文（报告正文）】**
> * `"Your files have been encrypted. Pay to decrypt."`（您的文件已被加密，请付款解密。）

![阶段 3 实景（报告原图）：受感染设备向 apimantax.otax.fun 上报设备信息、锁屏状态与运营商遥测的注册通信](../../../../assets/report_screenshots/p1_perm/zimperium-com-cb076de660_5af6503a.png)

#### 阶段 4：接管前台界面弹出双向敲诈聊天窗与持续骚扰控制

* **行为序列与强迫交互**：
  1. 完成加密或接获锁屏指令后，木马强行接管手机前台并弹出由 Firebase 后端驱动的交互式敲诈聊天界面，使攻击者能够实时对受害者施压并开展双重勒索谈判。
  2. 在 v2 变体中新增持久化锁屏遮罩、应用访问封锁及全屏透明触控拦截层（屏蔽一切点击与滑动），并可远程循环弹出高频告警框、全屏播放任意视频、每 `600ms` 闪烁弹出持续约 `2.5s` 的“惊吓”悬浮图，以及调用本机 TTS 引擎外放指定语音，以干扰视线、掩护后台窃密并逼迫受害者屈服。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 持久化锁屏提示页与屏幕敲诈界面要求受害者联系指定外部“管理员”（administrator）沟通解锁与赎金支付事宜。

---

### 真实样本静态逆向与代码对抗特征

* **动态 C2 与通道演进架构**：采用 GitHub 仓库动态托管活跃域名（实现代码零修改下的基础设施快速切换），由 v1 的 HTTPS + Firebase 轮询演进至 v2 的 WebSocket 双向长连接，大体积录屏与图片外传分流至第三方文件服务 `Catbox`。
* **权限与系统边界对抗**：组合设备管理员防卸载、悬浮窗触控劫持及无障碍服务节点读取（针对 WhatsApp/Telegram 模拟点击采集聊天内容）；加密模块在 Android 9 及以下有效穿透外部存储，但在 Android 10+ 受原生 Scoped Storage 沙箱约束而大幅缩小破坏半径。
* **高层次战术归类（不超过 3 类）**：初始访问（Initial Access，钓鱼与第三方网盘侧载）、凭据窃取（Credential Access，锁屏覆盖层、无障碍与通知拦截）、影响（Impact，本地文件加密、界面锁定与实时交互敲诈）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mantax Otax: Indonesian Mobile Ransomware with Spyware Integration, Device Admin Request & On-Screen Extortion Chat - Zimperium](https://zimperium.com/blog/mantax-otax-indonesian-mobile-ransomware-with-spyware-integration)
