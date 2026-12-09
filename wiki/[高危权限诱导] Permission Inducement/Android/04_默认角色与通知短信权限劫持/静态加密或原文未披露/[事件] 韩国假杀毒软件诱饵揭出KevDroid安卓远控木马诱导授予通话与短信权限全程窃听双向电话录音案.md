# [事件] 韩国假杀毒软件诱饵揭出KevDroid安卓远控木马诱导授予通话与短信权限全程窃听双向电话录音案

* **攻击类型**：高危权限诱导 / 假冒杀毒软件 Android 远控间谍木马（Fake AV RAT；涉及社会工程投递与移动终端隐私收集）
* **活跃时间与地区**：2018年2月（Variant 2 现身下载服务器）至 2018年4月2日（Cisco Talos 继韩国 EST Security 之后公开披露） · 韩国及韩语移动用户（C2 服务器部署于韩国境内）；共披露 2 个 KevDroid Android 变种及同源服务器关联的 Windows 端 PubNubRAT 样本，属小范围定向监控活动
* **涉事软件与样本**：伪装韩国移动反病毒工具（Variant 1 应用名为 `"Update"`、采用 Android Droid 图标；Variant 2 应用名为 `"PU"`、空白图标；代码作者标签含 `"Kevin"`）；恶意家族 `KevDroid`（Android RAT，复用 GitHub 开源 `aykuttasil` 通话录音库）及同服托管的 Windows `.NET` 木马 `PubNubRAT`（借合法 `PubNub` 数据流网络通信）；APK 分发 `hxxp://cgalim[.]com/admin/hr/1.apk`，C2 接收端 `hxxp://cgalim[.]com/admin/hr/pu/pu.php`；关联分发路径 `hxxp://cgalim[.]com/admin/hr/hr.doc`、`hxxp://ebsmpi[.]com/ipin/360/`；核心权限涵盖通话录音、短信、通话记录、通讯录、定位及文件存储；SHA-256：`f33aedfe5ebc918f5489e1f8a9fe19b160f112726e7ac2687e429695723bca6a`（KevDroid Variant 1）、`c015292aab1d41acd0674c98cd8e91379c1a645c31da24f8d017722d9b942235`（KevDroid Variant 2），关联 Windows/RTF 样本 `6b1f2dfe805fa0e27139c5a4840042599262dbbf4511a118d3fba3d4ec35f2d7`（`bitcoin-trans.doc`）、`dd3f5ad44a80e7872e826869d270cbd5c0dc4efafff6c958bd1350ce1db973eb` / `7a82cc0330e8974545d5a8cdca95b8d87250224aabc6a4f75a08dddaebb79670`（`hr.doc`）、`90abfe3e4f21b5a16cd1ff3c485f079f73f5e7bbaca816917204858bb08007fc`（`Ant_4.5.exe`）、`d24d1b667829db9871080b97516dbe2e93ffaa3ac6fb0a4050a7616016c10d32` / `9ff7240c77fca939cde0eb1ffe7f6425c4dcfde2cdd1027dde6d07386c17f878`（`Ant_3.5.exe`）、`86887ce368d9a3e7fdf9aa62418cd68daeea62269d17afb059ab64201047e378`（`Servlet.exe`）、`4cb16189f52a428a49916a8b533fdebf0fe95970b4066ce235777d3e95bff95b`（`360TS_Setup_Mini.exe`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假杀毒软件诱饵分发与定向接触

* **行为序列与强迫交互**：
  1. 攻击者以韩国本地化 Android 防病毒软件（Fake Antivirus）作为伪装诱饵，将 `KevDroid` 安装包（`1.apk`）托管于韩国境内服务器 `cgalim[.]com`，面向韩国移动用户定向投递。
  2. 同源服务器同时服务于 Windows 端攻击链：利用含韩语内容的 RTF 诱饵文档 `bitcoin-trans.doc`（讲述中国比特币持有量与交易现状）触发文档漏洞下载后续载荷 `hr.doc` 及 `PubNubRAT`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：侧载伪装应用落地

* **行为序列与强迫交互**：
  1. 受害者在移动端下载并侧载安装假冒杀软 APK。2018年3月捕获的 Variant 1 安装后在桌面伪装为系统更新类名称 `"Update"` 并显示通用 Android 机器人图标；2018年2月捕获的 Variant 2 则命名为 `"PU"` 且采用空白图标以降低存在感。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名】**
> * Variant 1：`"Update"`（更新）
> * Variant 2：`"PU"`

![阶段 2 实景（报告原图）：KevDroid Variant 1 安装后在 Android 桌面呈现为通用图标与“Update”应用名称](../../../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-e2df9eede0_24c2ed3e.png)

#### 阶段 3：端内高危权限获取与静默提权

* **行为序列与强迫交互**：
  1. 应用借助安全防护与系统更新伪装，诱导用户授予通话录音、短信、通讯录、通话记录、定位及存储等高危权限。
  2. Variant 2 额外在 APK 内打包名为 `POC` 的 32 位 ELF 模块，在未修补的旧版 Android 设备上尝试利用已知内核漏洞（CVE-2015-3636）获取 Root 权限，以绕过常规交互弹窗并扩大跨应用文件访问范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量通信隐私采集、双向通话录音与 C2 回传

* **行为序列与强迫交互**：
  1. 两个变种均基于开源录音组件静默录制受害者通话音频，并持续搜集已安装应用列表、本机号码、设备唯一 ID、通讯录、历史短信、通话记录、邮件及照片；其中 GPS 位置信息每 10 秒高频采集一次。
  2. Variant 2 扩展了摄像头录像、环境录音、浏览历史窃取与本地文件窃取能力，并通过本地 SQLite 数据库暂存窃取结果。
  3. 采集到的全量数据与录音文件统一通过 HTTP POST 回传至 `hxxp://cgalim[.]com/admin/hr/pu/pu.php`，可用于窃取短信验证码、企业邮件及个人隐私勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化复用与结构演进**：Variant 1 直接保留了 GitHub 开源 Android 通话录音项目（`aykuttasil`）的原始命名与框架；Variant 2 在保留基础监控能力的同时改为采用 SQLite 数据库管理本地缓存，并内嵌针对 32 位环境的提权二进制文件（`POC`）以获取持久隐蔽的高权限访问。
* **跨平台基础设施与隐蔽通信设计**：同一控制服务器同时托管 Android 端 `KevDroid` 与 Windows 端 `.NET` 木马 `PubNubRAT`。后者采用异或加密的配置文件（`desktops.ini`）并借助合法商业数据流服务 `PubNub` 的加密通道转发远控指令，同时在样本中嵌入疑似误导归因的中文拼音字符串（`"Haizi"`），以此增加网络流量检测与溯源分析的难度。
* **防御与检测要点**：针对非官方渠道侧载的“安全/更新”类应用，端侧应对高频定位轮询、通话期音频采集及内嵌本地 ELF 提权组件实施组合行为审计与阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake AV Investigation Unearths KevDroid Android RAT Recording Phone Calls & Stealing SMS - Cisco Talos](https://blog.talosintelligence.com/fake-av-investigation-unearths-kevdroid)
