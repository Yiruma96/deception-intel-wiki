# [事件] Cyble披露越南RedHook银行木马（2025-07）：仿冒国家银行与交警APK诱导无障碍与悬浮窗远控链

* **攻击类型**：Android 银行木马（Banking Trojan）/ 高危权限诱导（无障碍服务 + 悬浮窗 + 媒体文件访问 + `MediaProjection` 屏幕录制）+ WebSocket 远程控制（RAT）+ 键盘记录 + WebView 钓鱼收割
* **活跃时间与地区**：公开暴露的 AWS S3 基础设施至少自 2024 年 11 月起活跃（S3 目录记录显示 `2024-11-27` 已上传 APK 与截图），首批在野恶意样本于 2025 年 1 月被观测，2025 年 7 月由 Cyble Research and Intelligence Labs（CRIL）公开披露 · 越南（部分钓鱼模板界面留有印度尼西亚语，代码日志及 S3 桶内截图含中文字符串，推测开发者或团伙具备中文背景） · 定量指标：C2 响应返回的自增用户 ID 已达 `570`（表明疑似已感染超 500 台设备）；关联同团伙此前针对越南用户的 `mailisa[.]me` Facebook 美妆诈骗案中，受害者被骗转账超 10 亿越南盾（1 billion VND），S3 桶内亦留存向 `DTMG TRADING CO. LTD D MAILISA` 支付 550 万越南盾（5.5 million VND）的交易回执截图；VirusTotal 上初始检出率极低。
* **涉事软件与样本**：
  * **恶意家族**：RedHook（Android 银行木马 / RAT）
  * **伪装实体与安装包**：越南国家银行（State Bank of Vietnam，`SBV.apk`）、Sacombank（西贡商信银行）、越南中央电力公司（Central Power Corporation）、越南交警部门（CSGT，Traffic Police of Vietnam）、越南政府机构（Government of Vietnam，`Chinhphu.apk`），以及关联“MaiLisa”美容院主题（`mailisa[.]me`）
  * **钓鱼与分发基础设施**：钓鱼网站 `sbvhn[.]com/`；载荷分发 URL `hxxps://nfe-bucketapk.s3.ap-southeast-1.amazonaws[.]com/SBV.apk`、`dzcdo3hl3vrfl.cloudfront[.]net/Chinhphu.apk`；WebView 历史关联域名 `mailisa[.]me`；公开暴露存储桶 `android-remote.s3.ap-southeast-1.amazonaws.com`
  * **C2 与 WebSocket 通道**：HTTP C2 `api9[.]iosgaxx423.xyz`（接口 `/auth/V2/login`、`/member/info/addDevice`、`/file/upload/`）、`adsocket[.]e13falsz.xyz`；WebSocket 远控域名 `skt9[.]iosgaxx423.xyz`、`api5[.]jftxm.xyz`
  * **高危权限与 API**：无障碍服务（Accessibility Service）、悬浮窗权限（Overlay / `SYSTEM_ALERT_WINDOW`）、媒体文件访问权限、屏幕录制（`MediaProjection` API）、摄像头拍照、短信与通讯录读取、应用静默安装/卸载权限
  * **样本 SHA-256 哈希**：
    * `0ace439000c8c950330dd1694858f50b2800becc7154e137314ccbc5b1305f07`
    * `ebc4bed126c380cb37e7936b9557e96d41a38989616855bb95c9107ab075daa3`
    * `f33ebe44521abb954ec6b1c18efc567fe940ae8b7b495a302885ecefceba535b`
    * `41d09fb33d7696833c11c739a3b0929cd0bff70c29c1a8d00a9c2041c8d0b863`
    * `5427ce8b04fc8a09391c2f6eeed44230d256640e1e74f20a1c1f2fcdabea32df`
    * `ac8b2617d487e0d7719d506333c3ad4afbd014aedf75d684f072ae6f3c544dbc`
    * `ecc1ccc0f2e1b925834a63f0dc1f514c83329427f308575f417cc4799539398c`
    * `8f4d41b11338583959d3d297cdb0c01214f84dfddc5dcdf25f8463f9c2d442d9`
    * `8afbbc53e0b69e22ab444ba69718d543469efb4af2c65bcd27a47f12211a0a67`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒央行与政务/公共事业门户）

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿越南国家银行（State Bank of Vietnam）的钓鱼站点 `sbvhn[.]com/`，并同步制作仿冒 Sacombank、越南中央电力公司、越南交警部门（CSGT）及越南政府机构等可信实体的伪装品牌与官方图标变种。
  2. 此外，样本内嵌的 WebView 组件曾接收下发域名 `mailisa[.]me`——该域名关联此前在 Facebook 接触受害者、以折扣化妆品销售骗取超 10 亿越南盾（1 billion VND）后又借退款跳转实施二次诈骗的团伙，显示该团伙从传统社交工程诈骗向银行木马升级演化。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼网页 `sbvhn[.]com/` 冒用越南国家银行官方品牌标识，诱导访问用户相信其为银行官方服务入口并点击下载客户端；样本亦复用 Sacombank、电力公司、交警 CSGT 及政府机构图标以获取受害者信任。

#### 阶段 2：诱导进入与下载/侧载（云存储托管仿冒 APK）

* **行为序列与强迫交互**：
  1. 受害者在 `sbvhn[.]com/` 点击下载按钮后，浏览器从 AWS S3 存储桶 `hxxps://nfe-bucketapk.s3.ap-southeast-1.amazonaws[.]com/SBV.apk`（另有通过 CloudFront 分发的 `dzcdo3hl3vrfl.cloudfront[.]net/Chinhphu.apk`）拉取恶意安装包。
  2. 受害者绕过 Google Play 官方商店限制，在系统提示下完成 `SBV.apk` 等第三方安装包的侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入（仿冒核验界面与多维高危权限诱导）

* **行为序列与强迫交互**：
  1. RedHook 安装并首次启动后，立即呈现仿冒越南国家银行的钓鱼登录页，诱导受害者输入账号登录凭据。
  2. 随后样本请求访问设备媒体文件，并进一步升级权限诱导，提示受害者前往系统设置开启无障碍服务（Accessibility Services）并授予悬浮窗覆盖权限（Overlay Permissions）。
  3. 当受害者提交初步凭据后，木马将数据回传至 `api9[.]iosgaxx423.xyz/auth/V2/login`，换取 JWT 访问令牌（Access Token）与客户端 ID（Client ID），并向 `/member/info/addDevice` 上报设备编号、锁屏类型、品牌及屏幕方向等信息完成设备注册，随后拉取含自增用户 ID（分析时已至 `570`）的客户端信息。
  4. 紧接着，样本按顺序推进多步钓鱼收集流程：
     - **身份核验钓鱼**：弹出仿冒身份证件核验界面，指示受害者拍摄并上传公民身份证照片，经 `/file/upload/` 接口上传至 C2。
     - **银行账户详情钓鱼**：跳转至下一阶段钓鱼页面（报告指出该部分界面仍使用印度尼西亚语模板，尚未完成越南语本地化），诱导填写银行名称、账号、姓名、住址、出生日期等敏感资料。
     - **密码与双因素口令钓鱼**：在收集银行详情后，弹出密码采集界面套取 4 位数字密码及 6 位双步验证码（2FA Code）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装启动后首屏展示仿冒越南国家银行登录界面提示用户输入登录凭据，随后先后弹出媒体文件访问请求、开启无障碍服务及允许悬浮窗权限引导；进入钓鱼工作流后，依次提示用户拍摄上传公民身份证件照、补充银行名称/账号/姓名/住址/生日信息，并最终要求输入 4 位密码与 6 位双步验证码。

#### 阶段 4：窃密、盗刷与收割（键盘记录、MediaProjection 录屏与 WebSocket 34 指令远控）

* **行为序列与强迫交互**：
  1. **全局键盘记录**：持续捕获受害者的全部按键输入，连同所在应用包名与当前活动页面类名一并回传至 C2 服务器。
  2. **WebSocket 长连接与实时屏幕流传输**：木马通过 `skt9[.]iosgaxx423.xyz`（及 `api5[.]jftxm.xyz`）建立 WebSocket 通道并周期性发送 `ping`/`pong` 保活；在收到录屏指令后调用 Android `MediaProjection` API 持续截取屏幕画面并转换为 JPEG 图像回传，使攻击者能够实时监控屏幕操作并下发精确坐标点击。
  3. **34 条远程控制指令执行**：服务端通过数值指令码（`10001`–`10034`）遥控设备，执行收集短信列表与通讯录、采集已安装应用列表、模拟点击/滑动/长按与文本输入/删除、弹出全屏密码/证件钓鱼框、调起摄像头拍照、下载安装或卸载指定应用、锁屏/解锁及重启设备等操作。
  4. **公开 S3 云端留存赃物**：攻击者利用公开可访问的 AWS S3 存储桶留存回传图像、钓鱼模板、PDF 文档及调试/操作截图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：恶意团伙公开暴露的 AWS S3 存储桶 XML 目录清单，显示 2024 年 11 月起上传的 APK 载荷与窃密截图图像](../../../../assets/report_screenshots/p1_perm/cyble-com-cd38d8ee99_9c93dc71.png)

---

### 真实样本静态逆向与代码对抗特征

* **HTTP C2 认证与设备注册协议**：
  * 登录与鉴权端点：`api9[.]iosgaxx423.xyz/auth/V2/login`，提交窃取凭据后返回 JWT Access Token 与 Client ID，用于构造后续全部请求的自定义认证头。
  * 设备画像上报端点：`/member/info/addDevice`，收集设备号、锁屏类型（lock type）、品牌（brand）及屏幕方向（screen orientation）。
  * 证件图像外传端点：`/file/upload/`，回传受害者拍摄的身份证件图片。
* **WebSocket 远控通道与 34 条数值指令集（`skt9[.]iosgaxx423.xyz`）**：
  * `10001`：收集设备信息；`10002`：执行滑动（Swipe）；`10003`：在指定 (x, y) 坐标执行点击；`10004`：创建悬浮覆盖窗口；`10005`：下拉打开状态栏；`10006`：收集通讯录列表；`10007`：收集已安装应用列表；`10008`：收集短信列表；`10009`：发送当前屏幕界面文本/节点信息；`10010`：下载并安装 APK 文件；`10011`：卸载应用；`10012`：写入文本至剪贴板；`10013`：向编辑框输入文本；`10014`：清除编辑框文本；`10015`：执行返回（Back）操作；`10016`：返回桌面（Home）；`10017`：跳转最近任务界面；`10018`：启动屏幕捕获（`MediaProjection` 转 JPEG 连续推流）；`10019`：配置发送当前屏幕信息的参数；`10020`：锁定设备；`10021`：解锁设备；`10022`：弹出全屏密码输入对话框；`10023`：弹出全屏身份核验对话框；`10024`：关闭对话框界面；`10025`：截取单张屏幕截图；`10026`：调用摄像头拍照；`10027`：重启设备；`10028`：疑似查杀运行中应用（根据函数名推断，该版本尚未实现）；`10029`：打开无障碍服务设置；`10030`：请求安装其他应用权限；`10031`：设置调试参数；`10032`：打开进度对话框；`10033`：基于 (x, y) 坐标执行滑动；`10034`：执行长按操作。
* **多语言开发留痕**：代码日志及公开 S3 桶内 WebSocket 通信截图中包含大量中文字符串，同时钓鱼页面残余印度尼西亚语界面，体现出跨语种模板复用与中文开发团伙特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RedHook: A New Android Banking Trojan Targeting Users in Vietnam - Cyble](https://cyble.com/blog/redhook-new-android-banking-targeting-in-vietnam)
* 本地真实样本总库归档（SHA-256 `41d09fb33d7696833c11c739a3b0929cd0bff70c29c1a8d00a9c2041c8d0b863`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_41d09fb33d7696833c11c739a3b0929cd0bff70c29c1a8d00a9c2041c8d0b863.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, BIND_DEVICE_ADMIN, READ_SMS, READ_CONTACTS
* 本地真实样本总库归档（SHA-256 `5427ce8b04fc8a09391c2f6eeed44230d256640e1e74f20a1c1f2fcdabea32df`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_5427ce8b04fc8a09391c2f6eeed44230d256640e1e74f20a1c1f2fcdabea32df.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, BIND_DEVICE_ADMIN, READ_SMS, READ_CONTACTS
