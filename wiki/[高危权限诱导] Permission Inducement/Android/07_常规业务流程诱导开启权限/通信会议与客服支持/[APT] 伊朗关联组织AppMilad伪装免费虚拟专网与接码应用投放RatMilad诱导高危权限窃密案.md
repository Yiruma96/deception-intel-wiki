# [APT] 伊朗关联组织AppMilad伪装免费虚拟专网与接码应用投放RatMilad诱导高危权限窃密案

* **攻击类型**：APT 移动间谍软件与高危权限诱导（伪装免费 VPN 与虚拟号码接码验证工具，诱导批量授予隐私权限并侧载远控）
* **活跃时间与地区**：2022 年 10 月公开披露 · 中东地区企业移动设备及伊朗等社交访问受限地区 · 截至 Zimperium 报告发布时该波次已下线；Telegram 分发帖文浏览量超 4,700 次、外部转发超 200 次；样本初次发现时 VirusTotal 尚无任何检出记录
* **涉事软件与样本**：
  * **归因组织与恶意家族**：AppMilad（Zimperium 研判攻击者从 AppMilad 团伙获取代码并集成至伪装应用）、`RatMilad`（Android 远控木马 / 间谍软件）
  * **伪装应用名称**：早期版本 `TextMe`（`Text Me`，伪装为提供虚拟号码欺骗能力的 VPN 应用）；升级改版 `NumRent`
  * **涉案包名**：`com.example.confirmcode`、`com.example.confirmcodf`、`com.example.confirmcodg`
  * **分发站点与 C2 基础设施**：`http://numrent.shop`（伪装产品官网）、`http://textme.network:2082/j/`（C2 指令与回传接口）、`api.numrent.shop`
  * **诱导授予权限与敏感能力**：通讯录、通话记录、短信读取与发送、精确 GPS 定位、媒体与外部存储文件管理（读/写/删）、麦克风录音、摄像头拍照与录像、设备账户与已安装应用权限列表读取，以及为自身配置新权限（含授予无障碍服务的能力）
  * **SHA-256 哈希清单**：
    * `31dace8ecb943daa77d71f9a6719cb8008dd4f3026706fb44fab67815546e032`
    * `3da3d632d5d5dde62b8ca3f6665ab05aadbb4d752a3e6ef8e9fc29e280c5eb07`
    * `0d0dcc0e2eebf07b902a58665155bd9b035d6b91584bd3cc435f11beca264b1e`
    * `12f723a19b490d079bea75b72add2a39bb1da07d0f4a24bc30313fc53d6c6e42`
    * `bae6312b00de73eb7a314fc33410a4d59515d56640842c0114bd1a2d2519e387`
    * `30e5a03da52feff4500c8676776258b98e24b6253bc13fd402f9289ccef27aa8`
    * `c195a9d3e42246242a80250b21beb7aa68c270f7b2c97a9c93b17fbb90fd8194`
    * `73d04d7906706f90fb81676d4f023fbac75b0047897b289f2eb34f7640ed1e7f`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交频道宣传与独立产品页引流

* **行为序列与强迫交互**：
  1. 攻击者在 Telegram 频道、社交媒体及通讯工具中投放恶意应用广告链接（Zimperium 追踪到的 Telegram 分发帖文浏览量超过 4,700 次，外部转发超过 200 次）。
  2. 针对所在国家受限或需要注册第二个已验证社交账号的群体，攻击者先以 `TextMe`（`Text Me`）名义宣传其为具备虚拟号码欺骗（phone number spoofing）能力的 VPN 应用，声称可协助验证 WhatsApp、Telegram 等主流通讯及社交账号。
  3. 后续迭代为图形界面翻新、更名后的 `NumRent` 应用，并专门搭建 `http://numrent.shop` 独立产品网站进行包装，增强受害者对应用合法性的信任。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在 Telegram 及产品宣传页宣称，该应用为支持 VPN 与虚拟号码欺骗（phone number spoofing）的工具，可帮助用户验证 WhatsApp、Telegram 等受限社交平台账号或注册第二验证账号，诱导用户点击分发链接获取工具。

#### 阶段 2：绕过官方商店诱导侧载安装

* **行为序列与强迫交互**：
  1. 该间谍软件从未在 Google Play 等任何官方 Android 应用商店上架。
  2. 受害者通过 Telegram 分发链接或 `numrent.shop` 页面下载假冒 `TextMe` / `NumRent` 的安装包（包名包括 `com.example.confirmcode`、`com.example.confirmcodf`、`com.example.confirmcodg`），并在攻击者引导下通过侧载（sideloading）方式将其安装至 Android 终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：启动阶段集中索取全量敏感权限

* **行为序列与强迫交互**：
  1. 受害者尝试打开并运行假冒 `TextMe` / `NumRent` 应用时，界面引导用户将应用接入多项设备服务并连续弹出系统权限申请框。
  2. 应用在安装与启动过程中诱导受害者批准近乎完整的设备访问权，涵盖查看通讯录、通话记录、精确设备位置、媒体与外部存储文件管理、读取与发送短信、拨打电话、设备设置访问以及麦克风录音权限。
  3. 在用户逐项批准访问权限后，隐藏于伪装外壳内的 RatMilad 恶意载荷在终端正式激活并驻留后台。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 尝试运行伪装应用时，界面以开启虚拟号码验证及应用正常运行为由，连续提示用户授予访问通讯录、GPS 位置数据、文件管理、通话记录、短信收发及声音录制等多项高危系统权限。

#### 阶段 4：静默建联、全量数据外传与远控窃密

* **行为序列与强迫交互**：
  1. **初始握手与批量窃密**：RatMilad 向 C2 接口 `http://textme.network:2082/j/` 发起 `POST` 握手请求（`jobID: 0`、`requestType: 1`）并上报设备 MAC 地址；随后自动依次通过 `requestType: 5` 批量上传通讯录（`jobID: 2`）、全部收件箱/发件箱/草稿箱/失败及队列短信（`jobID: 1`）、通话记录（`jobID: 3`）、`/mnt/sdcard/` 递归目录文件树（`jobID: 20`）、`AccountManager` 账户列表（`jobID: 12`）、剪贴板内容（`jobID: 22`）及最近已知 GPS 坐标（`jobID: 19`）。
  2. **长期驻留与指令轮询**：初始化上传完成后，木马以 `requestType: 2`（携带 `AppID: randomUUID` 与 MAC 地址）在后台无限期等待并轮询 C2 下发的 JSON 指令（解析 `jobType` 字段，仅当 `jobType` 为 `-1` 时退出）。
  3. **按需远控与权限扩展**：根据 `jobType` 执行定向窃密与控制指令，包括提取指定数量短信与通话记录、采集 SIM 卡信息（手机号、国家码、IMEI、SIM 状态与运营商）、文件目录枚举与文件读/写/删/递归上传、按 `initDelay` 与 `duration` 参数静默录制环境音频、调用摄像头拍照录像、收集已安装应用及权限清单，以及在内部记录并动态配置新应用权限（可用于授予无障碍服务等高危权限）。被窃取的企业与个人数据、照片和私密通话录音随后被用于渗透企业内部系统、情报收集或敲诈勒索。
* **真实诱骗原话 / 界面文案**：本阶段全程于后台静默运行，原文未披露界面诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **C2 通信协议与任务调度结构**：
  * 通信接口：`POST http://textme.network:2082/j/`
  * 初始化批处理 `jobID` 与载荷映射（`requestType: 5`）：
    * `jobID: 0`（`requestType: 1`）：设备 MAC 地址握手
    * `jobID: 1`：SMS 列表（`inbox`、`sent`、`draft`、`outbox`、`failed`、`queued`、`ALL`）
    * `jobID: 2`：联系人列表（Contact List）
    * `jobID: 3`：通话记录（格式化为 `Date: %s Number: %s Type: %s Duration: %s`）
    * `jobID: 12`：`AccountManager` 账户名称与类型
    * `jobID: 19`：`locationManager.getLastKnownLocation` 位置信息
    * `jobID: 20`：`/mnt/sdcard/` 递归目录清单
    * `jobID: 22`：剪贴板实时数据
  * 指令轮询参数：`requestType: 2`、`AppID: randomUUID`、`jobResult: <MAC 地址>`；服务端响应 JSON 中的 `jobType` 驱动后续行为（如 `smsCount`、`logCount`、`path`、`initDelay`、`duration` 等参数）。
* **设备指纹与权限采集字段（Zimperium 逆向源码片段）**：
  ```java
  hashMap0.put("manufacturer", Build.MANUFACTURER);
  hashMap0.put("model", Build.MODEL);
  hashMap0.put("brand", Build.BRAND);
  hashMap0.put("product", Build.PRODUCT);
  hashMap0.put("device", Build.DEVICE);
  hashMap0.put("host", Build.HOST);
  hashMap0.put("buildID", Build.ID);
  hashMap0.put("timezone", TimeZone.getDefault().getDisplayName());
  hashMap0.put("androidVersion", "0");
  hashMap0.put("perRequestDelay", "15");
  hashMap0.put("jitter", "5");
  hashMap0.put("packageName", this.context.getPackageName());
  hashMap0.put("IMEI", this.getIMEI());
  hashMap0.put("simInfo", this.getSimInfo());
  hashMap0.put("mac", this.getMACAddress(null));
  hashMap0.put("installSource", Globals.installSource);
  hashMap0.put("refID", "ww");
  hashMap0.put("grantedPermissions", this.getListOfGrantedPermissions());
  ```
* **动态权限追踪与扩展机制**：
  * 样本通过 `SharedPreferences` 列表维护并追踪自身已获取的权限状态，并实现 `Set new application permission` 与 `Delete permission` 指令接口；Zimperium 指出该机制可被用于为恶意应用授予无障碍服务（`Accessibility Services`）等银行木马及高危间谍软件常用权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender: Researchers Identify New Android Spyware That Can Steal Data and Record Audio](https://www.bitdefender.com/en-us/blog/hotforsecurity/researchers-identify-new-android-spyware-that-can-steal-data-and-record-audio)
  * [Zimperium zLabs: We Smell A RatMilad Android Spyware](https://zimperium.com/blog/we-smell-a-ratmilad-mobile-spyware)
