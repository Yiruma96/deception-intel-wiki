# [事件] CERT Polska剖析Google Play十万下载美颜相机Joker木马（2024-10）：绕过Wi-Fi切移动网络与静默订阅扣费链

* **攻击类型**：Android 官方商店话费欺诈木马（Joker Toll Fraud / Subscription Fraud） · 真实功能伪装掩护、远程解密二阶段载荷、强制切换蜂窝移动网络绕过 Wi-Fi 与后台隐蔽订阅自动确认
* **活跃时间与地区**：样本最后更新于 2024 年 9 月 17 日，2024 年 10 月 1 日由 CERT Polska 披露（披露时仍上架 Google Play 且下载量超过 100,000 次） · 波兰及欧洲多国（针对特定 SIM 卡 MCC/MNC 运营商，二阶段实证涵盖波兰计费通道 `epayment.teleaudio.pl` 与波兰语成功标识 `"Transakcja zakończona pomyślnie."`）
* **涉事软件与样本**：
  * **涉事上架应用**：伪装美颜相机 `com.onmybeauty.beautycamera`（Google Play 链接 `play.google.com/store/apps/details?id=com.onmybeauty.beautycamera`，入口 Activity 为 `com.onmybeauty.beautycamera.LoadingActivity`）
  * **高危与网络权限**：`CAMERA`、`WRITE_EXTERNAL_STORAGE`（`maxSdkVersion="28"`）、`INTERNET`、`CHANGE_NETWORK_STATE`、`ACCESS_NETWORK_STATE`、`com.google.android.gms.permission.AD_ID`
  * **C2 与远程载荷/计费通道**：主控配置域名 `kamisatu[.]top`（接口 `/setting/scenery`）；阿里云 OSS 二阶段载荷 `https://forga.oss-me-east-1.aliyuncs.com/Kuwan`（解密为 `decoded_kuwan.dex`）；目标波兰增值计费 API `https://epayment.teleaudio.pl/api2/...`（`/direct/proceed`、`/direct/confirm`、`/direct/status/`）
  * **样本 MD5 哈希**：一阶段 `1ad4d8037d6890f317dc28bb53c1eb03`（`com.onmybeauty.beautycamera.apk`）；二阶段载荷 `f508a96654c355b8bd575f8d8ed8a157`（`decoded_kuwan.dex`）；同期关联活动变体：`962c0590dd3d2cdb707e32ae8b30bcfc`（含原生库 `photolibrary.so` 的 XAPK 版本）、`bcfe46df4d66cc3c6f92d281ceac53e1`、`5942a2e46b29ddc1dd5d9373a8c419ad`、`62d9b7cff4a09d7c3b7e8bcf9d00d196`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google Play 官方商店十万下载正常功能伪装

* **行为序列与强迫交互**：
  1. 攻击者将 Joker 恶意载荷隐藏在一款名为 `Beauty Camera`（`com.onmybeauty.beautycamera`）的美颜相机应用中并上架 Google Play 官方商店。
  2. 截至 CERT Polska 2024 年 10 月 1 日发布分析时，该应用仍在架且累计获得逾 100,000 次下载；仅请求 `CAMERA`、存储、网络状态更改等符合相机类应用常规认知的权限，借官方商店背书与高下载量降低用户防备。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 应用商店宣传文案（CERT Polska 报告引用原文）】**
> * `"The beauty camera can replace the camera software on your original phone, allowing you to better capture beautiful memories."`（这款美颜相机可以替代你手机原有的相机软件，帮助你更好地记录美好回忆。）

#### 阶段 2：真机拍照界面掩护与 Toast 隐蔽传参动态解包

* **行为序列与强迫交互**：
  1. 用户下载安装并打开应用后，界面呈现与商店描述完全一致的真实相机取景器与拍照按钮（含前后镜头切换、闪光灯开关与相册入口），以此打消受害者疑虑。
  2. 在 `LoadingActivity.onCreate()` 初始化正常界面的同时，后台调用 `AbstractC1835n.m226m()` 通过字节数组异或运算解密出控制端域名 `kamisatu.top` 与接口 `/setting/scenery`，发起 `POST` 请求并把服务端返回的加密字符串同时传入原生方法 `BeautySoft.open(String)` 与 `Toast.makeText(...).show()`（利用 Toast 替代剪贴板传递数据以规避额外权限检测）。
  3. 此前以 XAPK 分发的旧版内置原生库 `libphotoset.so`/`photolibrary.so`，Google Play 上架新版则将 `.so` 移除以躲避静态审查；该原生逻辑负责解密返回字符串或从 `https://forga.oss-me-east-1.aliyuncs.com/Kuwan` 下载加密载荷并动态加载执行二阶段 `DEX`（`MainEntry.init()`）。
* **真实诱骗原话 / 界面文案**：原文未披露诱导权限提示弹窗话术（应用启动后以正常相机界面直接运行）。

![阶段 2 实景（报告原图）：Beauty Camera 安装启动后呈现完整正常的相机取景与拍照界面以掩护后台恶意加载](../../../../assets/report_screenshots/p1_perm/cert-pl-a9cf85386e_731f14fe.png)

![阶段 2 实景（报告原图）：jadx 反编译 LoadingActivity.onCreate 显示界面初始化同时调用 Network.init 与 Network.net 请求 C2 接口](../../../../assets/report_screenshots/p1_perm/cert-pl-a9cf85386e_2dc19427.png)

#### 阶段 3：SIM 卡地域筛选与绕过 Wi-Fi 强制切换蜂窝网络

* **行为序列与强迫交互**：
  1. 二阶段 `DEX` 执行后，首先调用 `TelephonyManager.getSimOperator()` 提取设备 SIM 卡的国家码（MCC）与移动网络码（MNC），核验受害者是否属于目标国家和运营商列表。
  2. 由于运营商 WAP / 直接账单代扣（Carrier Billing）高度依赖蜂窝网络 IP 鉴权，早期针对 Android 9.0 的 Joker 变体直接调用 `WifiManager.setWifiEnabled` 关闭 Wi-Fi；本案样本则利用已申请的 `CHANGE_NETWORK_STATE` 权限，通过 `ConnectivityManager.requestNetwork()` 显式申请具备互联网能力且传输类型为 `TRANSPORT_CELLULAR` 的网络，并配合 `ConnectivityManager.bindProcessToNetwork()` 将自身进程强行绑定至蜂窝移动数据，即使设备正连接 Wi-Fi 也能直通运营商计费通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：AES 加密下发计费任务、WebView 注入与短信拦截确认扣费

* **行为序列与强迫交互**：
  1. 确认处于目标移动网络后，木马将设备与运营商状态打包为 JSON，以目标 URL 字符串派生密钥通过 `AES/CBC/PKCS5Padding` 加密发送至 C2，并解密返回的付费服务订阅列表（`lybfta` 数组）。
  2. 木马在后台初始化启用 JavaScript 的隐藏 `WebView`，自动加载付费订阅页面并注入远端 JavaScript 脚本（含 `@JavascriptInterface` 桥接 `window.JBridge.call('dump', document.documentElement.outerHTML)`）模拟点击订购。
  3. 同步注册短信广播接收器（`C0042TXbyafmq`）拦截并读取收到的短信内容，结合内置的波兰 Teleaudio 计费协议状态机：提取参数 `pl_protocol` 中的手机号码（MSISDN）与 `TransactionId`，向 `https://epayment.teleaudio.pl/api2/typeundef_<product>/direct/proceed` 提交订购请求；随后用正则 `"2::(kod|PIN|code).*?(\\d{3,6})"` 截获确认短信中的 3 至 6 位 PIN 码，自动向 `/api2/ta/direct/confirm` 回传完成确认，并轮询 `/api2/ta/direct/status/<transaction>` 校验是否返回波兰语成功提示 `"Transakcja zakończona pomyślnie."`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱导话术（全流程在后台静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段动态加载与原生库剥离规避**：Play 商店版本在 `AndroidManifest.xml` 中仅暴露常规相机组件，通过 `AbstractC1835n.m226m()` 字节数组 XOR 解密 C2 地址并利用 `BeautySoft.open()` 动态加载远程 `Kuwan` DEX；同时利用新版移除本地 `.so`、旧版 XAPK 携带 `photolibrary.so` 的方式对抗商店自动化扫描。
* **蜂窝网络强制绑定（绕过 Wi-Fi）**：通过 `NetworkRequest.Builder().addCapability(12).addTransportType(0)` 请求蜂窝通路并调用 `bindProcessToNetwork()`，在不关闭用户可见 Wi-Fi 图标的前提下使应用内计费流量强制经由移动网络出口。
* **WebView JS 桥接与本地计费状态机双保险**：既支持 C2 下发动态脚本通过 `evaluateJavascript` 与 `JBridge` 自动化操作任意网页订阅流，又硬编码了针对 `epayment.teleaudio.pl` 的完整 JSON/Bearer Token/短信 PIN 正则（含波兰语关键词 `kod`）确认闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Dark Knight Returns: Joker malware analysis - CERT Polska](https://cert.pl/en/posts/2024/10/analiza-joker)
