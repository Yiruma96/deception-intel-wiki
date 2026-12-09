# [APT] GoldenCup行动借世界杯官方赛程直播应用上架Google Play分阶段诱导授权窃取八GB军政数据案

* **攻击类型**：高危权限诱导与官方应用商店分阶段动态加载间谍软件（社交专页引流至 Google Play、以真实赛程应用通过商店审核、运行期诱导授予敏感权限、MQTT 下发指令动态加载二阶段 `.dex` 载荷）
* **活跃时间与地区**：2018 年初（以 `GlanceLove`、`WinkChat` 蜜罐起步）至 2018 年 6–7 月（`goldncup[.]com` 注册于 2018 年 6 月 5 日，即世界杯开赛前一周；报告发布于 2018 年 7 月）；主要针对以色列国防军（IDF）士兵及以色列民众；安全人员在暴露的 C2 服务器目录中发现约 **8 GB** 被窃取数据。
* **涉事软件与样本**：
  * 攻击归属与涉事应用：归因于“Hamas”协调发起的 Android 间谍行动；主推伪装应用 **`Golden Cup`**（Google Play 开发者 **`Eliana Mount`**，分类 `Sports`，分级 `E Everyone`，包名 **`anew.football.cup.world.com.worldcup`**）；前期关联蜜罐应用 **`GlanceLove`**（`com.coder.glancelove`）、**`WinkChat`**（`com.winkchat`）
  * 钓鱼域名、C2 与传输协议：`goldncup[.]com`（NameCheap Inc. 注册）、`glancelove[.]com`、`autoandroidup[.]website`、`mobilestoreupdate[.]website`、`updatemobapp[.]website`、IP `107[.]175[.]144[.]26` 与 `192[.]64[.]114[.]147`；MQTT 协议（TCP `1883`）；HTTP 回传路径 `http://<domain>/apps/d/p/op.php`
  * 高危权限：位置追踪、通讯录、短信、外部存储读取与目录遍历、麦克风录音、通话录音、相机连拍及动态 `.dex` 加载
  * APK 与 DEX SHA-256 哈希：
    * APK：`166f3a863bb2b66bda9c76dccf9529d5237f6394721f46635b053870eb2fcc5a`、`b45defca452a640b303288131eb64c485f442aae0682a3c56489d24d59439b47`、`d9601735d674a9e55546fde0bffde235bc5f2546504b31799d874e8c31d5b6e9`、`2ce54d93510126fca83031f9521e40cd8460ae564d3d927e17bd63fb4cb20edc`、`67b1a1e7b505ac510322b9d4f4fc1e8a569d6d644582b588faccfeeaa4922cb7`、`1664cb343ee830fa94725fed143b119f7e2351307ed0ce04724b23469b9002f2`
    * 动态加载 DEX：`afaf446a337bf93301b1d72855ccdd76112595f6e4369d977bea6f9721edf37e`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交蜜罐转型与“官方世界杯”专页引流

* **行为序列与强迫交互**：
  1. 2018 年初，攻击者先以虚假 Facebook 个人资料搭讪以色列国防军士兵，试图诱导其安装 `GlanceLove` 和 `WinkChat` 社交木马，但收效有限。
  2. 2018 年 6 月 5 日（世界杯开赛前一周），攻击者注册 `goldncup[.]com` 并运营伪装官方赛事的 `"Golden Cup"` Facebook 专页，利用短链接将士兵与普通球迷引流至 Google Play。

![阶段 1 实景（报告原图）：goldncup[.]com 域名 Whois 查询记录，显示注册于 2018 年 6 月 5 日（世界杯开赛前一周），注册商为 NameCheap Inc.](../../../../assets/report_screenshots/p1_perm/www-security-com-71330e6a24_426d2abc.png)

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 早期阶段：利用虚假 Facebook 账号搭讪诱骗以色列国防军士兵转移至外部恶意社交平台（报告原文："mainly via fake Facebook profiles, attempting to seduce IDF soldiers to socialize on a different platform (their malware)"）。
> * 世界杯阶段：借伪装官方 `"Golden Cup"` Facebook 专页发布赛事资讯并附短链引导跳转至 Google Play 下载应用。

#### 阶段 2：真实赛事功能伪装上架 Google Play 商店诱导下载

* **行为序列与强迫交互**：
  1. 一阶段 APK 几乎未做代码混淆，将主体代码用于提供真实可用的世界杯分组、赛程表、实时比分与图片视频浏览功能，顺利绕过 Google Play 商店安全检测。
  2. 受害者点击商店中的 `Install`，在官方商店信任背书下完成安装。

![阶段 2 实景（报告原图）：Google Play 商店中的 Golden Cup 应用详情页（开发者 Eliana Mount），展示小组分组、赛程表、图片与视频集锦界面截图及应用描述](../../../../assets/report_screenshots/p1_perm/www-security-com-71330e6a24_b98b4811.png)

* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店应用简介与预览图原文】**
> * `"Golden Cup is The fastest app for live scores and fixtures for the world cup in 2018! See the full schedule for the tournament in one easy-to-use app."`（“Golden Cup 是获取 2018 年世界杯实时比分与赛程最快的应用！在一个易于使用的应用中查看完整赛事日程。”）
> * 商店预览图栏目标题：`"Groups"`（小组分组）、`"Group Stages"`（小组赛阶段）、`"Find Best World Cup Images"`（查找最佳世界杯图片）、`"Best Goals..."`（最佳进球集锦）

#### 阶段 3：一阶段设备摸底回传与运行时敏感权限诱导授权

* **行为序列与强迫交互**：
  1. 应用在正常提供赛程浏览与多媒体功能的同时，诱导用户授予存储、位置、通讯录、短信、麦克风与相机等高危运行时权限。
  2. 一阶段客户端静默采集设备基础信息及已安装应用列表上传至 C2，并通过 TCP `1883` 端口连接 MQTT 代理等待远程筛选指令（`Collect device info`、`Install app`、`Is online?`、`Change server domain`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段权限弹窗的逐字提示文案。

#### 阶段 4：热加载二阶段 `.dex` 载荷与 8 GB 军政民数据窃密

* **行为序列与强迫交互**：
  1. 选定目标后，C2 通过 MQTT 下发 `"install app"` 指令，客户端经 HTTP 拉取 AES-ECB 加密压缩包，解压并动态加载二阶段 `.dex` 载荷。
  2. 二阶段激活 `ConnManager`、`ReceiverManager` 与 `TaskManager` 切换至独立 C2 地址，周期性或随来电事件执行位置追踪、通讯录/短信/音视频与外部存储目录遍历上传、通话录音及相机连拍抓拍，最终在暴露的 C2 目录中累计窃取约 **8 GB** 数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段解耦规避审核架构**：
  * **一阶段（Google Play 上架包）**：以真实体育赛事功能为主体且无强混淆，仅保留基础设备画像采集与 4 个控制指令，通过上架后再热加载恶意载荷的方式规避商店静动态审核。
  * **二阶段（动态加载 `.dex`）**：封装 `ConnManager`（C2 连接管理）、`ReceiverManager`（来电与安装广播监听）及 `TaskManager`（11 项窃密任务调度）三大核心服务。
* **双信道通信与加密存储机制**：
  * 控制通道采用基于 TCP `1883` 端口的 MQTT 协议，使用硬编码认证凭据与单机唯一标识区分主题消息。
  * 文件传输采用明文 HTTP REST 接口（`http://<domain>/apps/d/p/op.php`），所有上传与下载文件均为 AES-ECB 模式加密的 `.zip` 压缩包，随机密钥嵌入加密文件固定偏移位置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GoldenCup: New Android Spyware Cyber Threat Targeting World Cup Fans](https://www.security.com/expert-perspectives/goldencup-new-cyber-threat-targeting-world-cup-fans)
