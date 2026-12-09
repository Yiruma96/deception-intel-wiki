# [事件] PoPETS（Panoptispy）实证Android应用内嵌无感录屏与会话回放SDK绕过MediaProjection授权弹窗与状态栏提示窃密

* **攻击类型**：高危权限规避与无感窃密（无权限进程内录屏 / 第三方会话回放 SDK 隐蔽采集 / 未披露多媒体外传）
* **活跃时间与地区**：2017 年 1 月至 4 月采样，2018 年 6 月录用并于 PoPETS 2018 年第 4 期发表（DOI：`10.1515/popets-2018-0030`） · 覆盖 Google Play 及 AppChina、Mi.com、Anzhi 四大全球与区域应用市场 · 静态分析 17,260 款 Android 应用，动态实测 9,100 款应用；共检出 21 例多媒体网络外传，其中 12 例确认为隐私泄露（9 例属未披露/超预期采集，5 例通过明文 HTTP 传输）；全样本中 84.6% 引用了截屏相关 API、9.8% 引用了屏幕录制 API；在 33 款嵌入 Appsee 的应用中仅 5 款调用了敏感视图遮蔽接口。
* **涉事软件与样本**：
  * **第三方会话回放与测试 SDK**：Appsee（包名 `com.appsee`，回传域名 `*.api.appsee.com`）、TestFairy（回传域名 `collector-7.testfairy.com`、`collector-10.testfairy.com`）。
  * **代表性实证涉事应用**：GoPuff（`com.main.gopuff`，即时配送应用，启动即通过 Appsee 外传屏幕 MP4 视频）、SAHIC（`com.allintheloop.sahic`，会议社交应用，静默向 TestFairy 上传 45 张 JPG 截图）、Hound（`com.hound.android.app`，向 `bh.houndify.com` 外传非预期截图）、Photo Cartoon Camera - PaintLab（`com.fotoable.paintlab`）、InstaBeauty（`com.fotoable.fotobeauty`，明文 HTTP 外传至 `paintlab.fotoable.net`）、Picas（`com.picas.photo.artfilter.android`，明文 HTTP 外传至 `api.picas.tech`）、FaceApp（`io.faceapp`）、Prisma（`com.neuralprisma`）及 Artisto（`com.smaper.artisto`）。
  * **涉及机制**：无需任何 `AndroidManifest.xml` 权限声明的进程内视图抓取接口（区别于需显式提示的 `MediaProjection` API）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借正常应用分发内嵌第三方会话回放 SDK

* **行为序列与强迫交互**：
  1. 开发者在常规消费级或企业级应用（如配送应用 GoPuff、会议应用 SAHIC、图像编辑应用）中集成 Appsee、TestFairy 等第三方分析/测试 SDK，未在应用商店标注测试版本，亦未在隐私政策中如实说明录屏或云端传图行为（部分应用如 Artisto 甚至沿用无关的游戏类通用隐私条款）。
  2. 第三方库完整继承宿主应用权限上下文，且利用 Android 权限模型对进程内视图抓取无访问控制的空白，在静态清单中无需声明任何高危录屏权限即可过审上架。
* **真实诱骗原话 / 界面文案**：

> **【Appsee 平台面向开发者的官方功能宣传原话】**
> * "[w]atch every user action and understand exactly how they use your app, which problems they’re experiencing, and how to fix them. See the app through your users’ eyes to pinpoint usability, UX and performance issues."（“观察用户的每一个操作，精确了解他们如何使用你的应用、遇到哪些问题以及如何修复。通过用户的视角查看应用，以定位可用性、体验和性能问题。”）

#### 阶段 2：规避系统授权弹窗与状态栏录制警示

* **行为序列与强迫交互**：
  1. 与 Android 官方跨应用录屏接口 `MediaProjection` 不同（后者要求显式交互且会在状态栏显示锁形/录制状态提示），会话回放 SDK 改用进程内视图渲染接口捕获当前应用画面。
  2. 受害者首次打开应用时不会看到任何系统录屏授权确认框，状态栏亦无录制提示图标，误以为当前交互完全处于本地私密状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（该机制以“零弹窗、零提示”的无感隐蔽交互为核心特征）。

#### 阶段 3：应用启动即静默录屏、连续截帧与未遮蔽采集

* **行为序列与强迫交互**：
  1. **GoPuff（Appsee 案例）**：应用在启动页生命周期回调中直接启动 Appsee 录制，且全样本中绝大多数集成该 SDK 的应用未调用停止/暂停逻辑；33 款含 Appsee 的应用中仅 5 款调用了 `markViewAsSensitive` 遮蔽敏感界面，导致邮政编码等个人隐私及未及时掩码的输入内容均被完整录下。
  2. **SAHIC（TestFairy 案例）**：在正式上架版本中保留测试截屏逻辑，未征得用户同意即周期性截取参会者搜索、联系人私信与问卷填写界面并附带当前 Activity 名称。
  3. **修图应用越界上传案例**：PaintLab 与 InstaBeauty 等 6 款摄影应用在用户仅选取或刚拍摄照片（甚至尚未决定保存或编辑）时，即在无任何联网提示下静默上传原图至远端服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：压缩外传与明文暴露风险

* **行为序列与强迫交互**：
  1. 采集端将连续画面编码为 MP4 视频或 JPG 截图序列，通过后台 HTTP/HTTPS 请求直接外传至第三方服务器（如 GoPuff 上传至 `c6e83853bc68d0b076811737cb58920b.api.appsee.com/upload`，SAHIC 向 `collector-10.testfairy.com` 上传 45 张截图）。
  2. 部分涉事应用（如 InstaBeauty、Picas 等 5 例）采用未加密的明文 HTTP 传输图像，使公共 Wi-Fi 或网络路径上的被动监听者亦可直接窃取用户画面与隐私照片。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无权限视图捕获与系统边界绕过**：Android 权限模型仅对摄像头（`CAMERA`）、麦克风（`RECORD_AUDIO`）与外部存储实施显式授权管控，而 `android.view.View.getDrawingCache()` 与 `android.view.View.getRootView()` 因同时承担界面渲染缓存与布局遍历等常规职责，未受权限系统约束。第三方 SDK 借此在宿主进程内持续抓取屏幕帧，彻底绕开 `MediaProjection` 的系统提示与审计机制，并可捕捉系统默认“短暂明文回显”的密码输入字符。
* **默认开启、缺失遮蔽的集成缺陷**：对 `com.main.gopuff` 的静态反编译表明，应用在首屏入口 `SplashActivity.onCreate()` 阶段即无条件初始化 `Appsee.start()`；在 33 款含 Appsee 的应用中，16 款调用 `start`、4 款调用 `startScreen`，但仅 2 款调用 `stop`、1 款调用 `pause`、5 款调用敏感视图标记接口 `markViewAsSensitive`，将隐私脱敏责任完全推给开发者导致普遍漏配。
* **过度授权与第三方库隐患**：静态测绘发现大量应用存在权限声明与 API 调用失配（例如音频与相机权限普遍过度申请，而 163 个可识别第三方库中有 25 个引用了媒体或截屏 API），为后续版本动态加载或第三方库越界窃密埋下风险；经研究团队负责任披露后，GoPuff 已从双端移除 Appsee SDK 并更新隐私协议。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Panoptispy: Characterizing Audio and Video Exfiltration from Android Applications - PoPETS](https://petsymposium.org/popets/2018/popets-2018-0030.pdf)
