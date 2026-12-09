# [事件] Kaspersky与Cyberint剖析SparkKitty跨端OCR窃密木马（2025-06与2026-07）：上架Google Play与App Store并滥用企业开发者工具分发假TikTok窃取相册助记词

* **攻击类型**：高危权限诱导（相册/媒体存储访问）与跨端 OCR 信息窃密
* **活跃时间与地区**：2024 年初首次发现（Cyberint 提及），2025-06-23 Kaspersky 公开披露，Cyberint 指标收录更新至 2025-06-30 与 2026-04-20 · 东南亚与中国 · Android 端 `SOEX` 在 Google Play 下架前累计下载超 10,000 次；Cyberint 收录 50 条代表性 IOC（含 3 个 SHA-256、3 个 SHA-1、29 个 MD5 及 15 条网络指标）
* **涉事软件与样本**：恶意家族 `SparkKitty`（`SparkCat` 演进版） · 伪装应用与渠道：iOS App Store `币coin`（开发者 `比特助手有限公司`，界面版本 `3.9.6`）；仿冒 App Store 钓鱼页企业级分发 `TikTok` 及博彩应用；Google Play `SOEX`（含加密交易功能的通讯应用）；第三方站点侧载加密投资应用、修改版 `TikTok` 克隆及博彩 APK · 网络基础设施：`i.bicoin.com.cn`、`h1997.tiktokapp.club`、`lt.laoqianf15.top`、`lt.laoqianf14.top`、`lt.laoqianf51.top`、`xt.xinqianf38.top`、`yjhjymfjnj.wyxbmh.cn`、`api.fxsdk.com`、`moabc.vip`、`byteepic.vip`、`accgngrid.com`，IPv4 `47.119.171.161`、`39.108.186.119`、`23.249.28.88`、`120.79.8.107` · 高危权限：相册/媒体存储读取权限 · SHA-256：`cdbe32fcb10606846035fff7c2f54d1b4306ef08c69364b9699b41dc695f41cd`、`9ca063d5716155d9e70ebda9370655c65dcf82bd013cc4b8fa7ebc4cee564073`、`5b4d879862d8bd8af65a4151967990ef830b8c41a812cfa22fa117b54dcc0da6`（另含 3 个 SHA-1 与 29 个 MD5）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店渗透与社交广告引流

* **行为序列与强迫交互**：
  1. 攻击者将恶意模块植入看似正常的加密货币交易/资讯类应用并上架官方商店（iOS App Store 上架 `币coin`，Google Play 上架 `SOEX`），利用官方商店背书降低用户戒心。
  2. 同时在 YouTube 等社交平台投放广告，推广假冒加密投资项目、修改版 TikTok 与博彩应用链接，将目标用户导流至第三方下载站或高仿 iOS App Store 的钓鱼网页。
* **真实诱骗原话 / 界面文案**：

> **【App Store 应用商店伪装文案（`币coin` 页面）】**
> * 「币coin」 / 「比特助手有限公司」 / 「合约预测 · 提前看到方向」 / 「高质活跃的用户社区」
>
> **【高仿 App Store 钓鱼页文案（`lt.laoqianf15.top`）】**
> * `"TikTok"` / `"4.9"` / `"9999+scores"` / `"The full score is 5"` / `"brief introduction: TikTok"` / `"information — dealer: TikTok"`（以满分高评与官方品牌信息仿冒商店详情页）

![阶段 1 实景（报告原图）：App Store 上架的伪装加密应用「币coin」详情与评论页](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-095679206d_d71b11ea.png)

![阶段 1 实景（报告原图）：仿冒 App Store 的钓鱼网页 lt.laoqianf15.top 诱导下载假 TikTok](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-095679206d_60bd5de8.png)

#### 阶段 2：企业级分发与第三方 APK 侧载

* **行为序列与强迫交互**：
  1. 在 iOS 钓鱼页上，诱导受害者通过 iOS 企业级应用分发开发者工具绕过 App Store 审核直接安装木马化 `TikTok` 或博彩应用。
  2. 在 Android 端，引导非官方商店渠道用户直接下载并侧载恶意 APK，或在部分已 Root 设备上借助 Xposed 模块维持持久化运行。
* **真实诱骗原话 / 界面文案**：

> **【高仿下载页安装引导按钮】**
> * `"Click Install"`（点击安装） / `"Installation tutorial"`（安装教程）

#### 阶段 3：端内授权场景下的相册权限诱导

* **行为序列与强迫交互**：
  1. 应用安装后按表面功能正常运行，在用户操作或登录授权流程中请求访问设备照片库/媒体存储权限（木马化 `TikTok` 还在授权阶段于个人资料页内嵌仅支持加密货币支付的可疑商店链接）。
  2. 受害者基于对正常应用功能的信任授予完整相册访问权，使木马获得持续读取与监控相册目录的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

#### 阶段 4：后台 OCR 扫描相册与加密资产凭据回传

* **行为序列与强迫交互**：
  1. 获取权限后，恶意模块静默监控相册目录变更，并调用内置光学字符识别（OCR）引擎周期性扫描本地图片与截图。
  2. 重点识别并提取包含加密货币钱包助记词、恢复短语、密码与二维码的截图内容，连同设备元数据静默上传至远程 C2 服务器以实施链上资产盗窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化伪装与框架隐藏**：iOS 样本将恶意功能隐匿于混淆处理的常规第三方与系统外观框架（如 `AFNetworking`、`libswiftDarwin.dylib`）内以规避商店静态审核；Android 端面向 Root 设备结合 Xposed 框架维持驻留。
* **高阶威胁阶段归属与防御缓解**：整体行为主要涵盖 **Initial Access**（商店上架与钓鱼侧载）、**Collection**（相册枚举与 OCR 截图提取）与 **Command and Control**（加密/图像回传）三大核心阶段。端侧防御应强制采用最小化单选照片选择器（Photo Picker）替代全盘相册授权，对非影像处理类应用中嵌入 OCR 引擎及后台媒体监听逻辑实施静态拦截，并阻断网页引导的企业描述文件安装链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky has discovered SparkKitty: a new Trojan spy on App Store and Google Play](https://www.kaspersky.com/about/press-releases/kaspersky-has-discovered-sparkkitty-a-new-trojan-spy-on-app-store-and-google-play)
  * [SparkKitty Malware: An Emerging Threat to Mobile Users - Cyberint](https://cyberint.com/blog/dark-web/sparkkitty-malware-an-emerging-threat-to-mobile-users)
