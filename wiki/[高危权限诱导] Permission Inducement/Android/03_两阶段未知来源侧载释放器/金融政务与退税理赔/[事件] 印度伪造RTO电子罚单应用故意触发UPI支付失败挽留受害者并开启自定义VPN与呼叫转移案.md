# [事件] 印度伪造RTO电子罚单应用故意触发UPI支付失败挽留受害者并开启自定义VPN与呼叫转移案

* **攻击类型**：高危权限诱导与银行/身份窃密木马（政务交通违章仿冒 + 两阶段隐藏图标释放器 + 自定义 VPN 流量控制及短信/USSD 接管）
* **活跃时间与地区**：2025 年 10 月首次在野观测（样本保护时间戳 `2025-09-11 09:03:30`，CYFIRMA 披露于 2025 年 12 月 11 日） · 印度 · 原文未披露具体受害人数及涉案金额。
* **涉事软件与样本**：伪装 `RTO Challan` / `e-Challan – Digital Traffic/Transport Enforcement Solution`（文件名 `RTO Challan_v10.0.apk`，2.49 MB，清单版本 `v12.0` / SDK 35）；包名 `com.ixstqn.android`（服务组件 `com.ixstqn.android.ServiceHandler`）；采用 `NP ApkControlFlowConfusion` (v3.1.32) 控制流混淆；C2 域名 `jsonserv[.]xyz`、`jsonserv[.]biz`；申请 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_PHONE_STATE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATION` 等高危权限；主载荷 SHA-256 `22cf70a0dd866a4f5addd5d339fad3894a4ebb3e97d597fd7dac9b08899052fb`（MD5 `0d299aea599b041ab6a532a778505bab`），一阶段释放器 SHA-256 `9209fc088cdcd7da0161cabf5b9384c2ca790214413ffb437452bcc865c58452`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 伪造违章罚单通知与初始侧载

* **行为序列与强迫交互**：
  1. 诈骗团伙通过多个手机号码在 WhatsApp 群发高仿交通违章告警，内嵌虚构的罚单编号、违章日期及车牌信息以制造紧迫感与官方可信度。
  2. 消息引导车主直接下载安装附带的 `RTO Challan` / `E-Challan` 恶意 APK（一阶段释放器）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充官方交通执法部门发出违章罚单通知，列示编造的罚单号、违章日期与车辆登记信息，指示车主安装指定的 “E-Challan” 或 “RTO Challan” 手机应用以核查并处理违章。

#### 阶段 2：虚假更新诱导「未知来源安装」与二阶段隐藏落地

* **行为序列与强迫交互**：
  1. 一阶段应用启动后立即弹出虚假“应用更新可用”对话框；受害者点击更新后，应用跳转系统“安装未知应用”设置页诱导授权。
  2. 获权后拉起同名同图标（`RTO Challan`）的二阶段 APK，制造原应用正常升级的假象。
  3. 二阶段载荷安装完成后不显示于系统应用抽屉，直接转入后台隐蔽运行。
* **真实诱骗原话 / 界面文案**：

> **【应用内虚假更新弹窗】**
> * `"App Update Available"`（“有可用应用更新”）
> * `"A new version of the app is ready for your device. Follow the steps below to download and install it."`（“新版本应用已为您的设备准备就绪，请按以下步骤下载并安装。”）

#### 阶段 3：诱导开启自定义 VPN、电信全权及电池优化白名单

* **行为序列与强迫交互**：
  1. 应用请求建立自定义 VPN 连接，经 `android.net.VpnService` 接管设备流量以隐匿 C2 通信并干扰安全工具监测。
  2. 二阶段隐藏载荷随即连环索取短信收发/读取、电话外呼与设备状态权限，并弹出忽略电池优化确认框以解除系统后台休眠限制，维持与远端服务器的持久通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统权限弹窗外的附加话术。

![阶段 3 实景（报告原图）：样本清单中 com.ixstqn.android.ServiceHandler 声明 BIND_VPN_SERVICE 与 android.net.VpnService 拦截操控本机流量](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-6ba0f4c30f_e38b64fb.png)

#### 阶段 4：高仿罚单收银台、“₹1 核验费”与故意触发 UPI 失败套密

* **行为序列与强迫交互**：
  1. 应用前台渲染仿冒 `e-Challan – Digital Traffic/Transport Enforcement Solution` 的政务表单，套取受害者姓名、手机号、母亲姓名、出生日期、Aadhaar 号及 PAN 卡信息。
  2. 随后要求支付 ₹1 作为所谓“车主信息核验费”并承诺 24 小时退还，提供银行卡、网银与 UPI 三种伪造收银通道，分别索取卡号/有效期/CVV/ATM PIN、网银账密及 UPI PIN。
  3. **故意报错挽留与降级引导**：当受害者选择 UPI 并输入 UPI PIN 时，应用故意返回支付失败提示，促使受害者反复尝试、保留安装包并转向暴露凭证价值更高的银行卡通道。
  4. 当受害者改填银行卡及 ATM PIN 后，界面伪造“支付成功”并提示需等待 24 小时审核，借此拖延时间阻止卸载。
* **真实诱骗原话 / 界面文案**：

> **【虚假 ₹1 核验费与银行卡稳控页面文案】**
> * `"verify the owner's details"`（原文提及界面宣称支付 ₹1 用于“核验车主信息”，并承诺 24 小时内退还）
> * `"Please wait 24 hours while your details are being verified."`（“请等待 24 小时，系统正在核验您的信息。”）

#### 阶段 5：后台 OTP 截获、USSD 呼叫转移与短信扩散收割

* **行为序列与强迫交互**：
  1. 趁受害者等待“24 小时核验”期间，木马采集设备指纹与多卡 SIM 信息经加密/混淆端点回传 C2，并实时截获银行短信 OTP，配合已窃取的银行卡、网银及身份信息完成实时盗刷。
  2. 滥用电话外呼权限触发 USSD 请求篡改呼叫转移设置，将银行核验来电转接至攻击者控制号码。
  3. 支持按远端下发号码列表在后台静默群发短信，用于二次传播钓鱼链接或中继指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单混淆与加固结构**：样本包名 `com.ixstqn.android` 偏离正规命名规范，面向 SDK 35 编译，Manifest 中包含 `{STRING_DECODE_ERROR}` 解码异常痕迹，且资源目录携带 `assets/protected_by_np/ApkControlFlowConfusion`（v3.1.32）配置元数据，用于控制流混淆与反逆向。
* **隐藏入口与流量隐蔽架构**：二阶段载荷将导出 Activity 归类为 `INFO` 而非 `LAUNCHER`，使其安装后在桌面与抽屉中完全不可见；同时注册 `com.ixstqn.android.ServiceHandler` 绑定 `android.net.VpnService`，在本地层面对流量进行接管、阻断或伪装以规避抓包与检测。
* **通信混淆与电信窃密模块**：C2 地址（`jsonserv[.]xyz` 设备注册与任务调度接口）以多段 Base64 碎片形式存储于代码中，运行时动态拼接解码；核心窃密模块涵盖 `DeviceInfo` 多 SIM 硬件指纹采集、底层 SMS PDU 实时拦截重建、`SmsManager` 静默群发以及主线程回调触发的 HTTP POST 数据回传机制（整体行为归属初始访问、防御规避与凭据/信息采集三类战术维度）。

![报告原图：AndroidManifest.xml 静态分析显示包名 com.ixstqn.android、SDK 35 及字符串混淆解码异常](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-6ba0f4c30f_e0553737.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RTO Challan Fraud: Technical Report on Two-Stage APK Abusing VPNService & Telephony Takeover - CYFIRMA](https://www.cyfirma.com/research/rto-challan-fraud-a-technical-report-on-apk-based-financial-and-identity-theft)
