# [事件] FakeCalls安卓语音钓鱼木马仿冒二十余家韩国金融机构诱导设为默认拨号器劫持银行核实通话案

* **攻击类型**：高危权限诱导 · 语音钓鱼（Vishing / Mishing）、系统默认拨号器角色劫持（Default Dialer Hijacking）、无障碍服务滥用与伪造官方通话界面欺诈
* **活跃时间与地区**：2022 年 4 月首次出现，2024 年 8 月（Check Point 年度报告汇总）及 2024 年 11 月 4 日（最新变体披露）持续活跃 · 主要针对韩国移动金融用户（Check Point 指出其专门面向韩国市场，且后续变体能力持续演进） · 可仿冒超过 20 家韩国金融机构与银行客户端，The Hacker News 披露的关联 Dropper 恶意包名达 9 个
* **涉事软件与样本**：
  * **恶意家族**：`FakeCalls`（又名 `FakeCall`、`Letscall`）
  * **仿冒对象**：逾 20 家韩国主流银行及消费金融服务应用，并伪造原生 Android 通话界面（Fake Call UI）
  * **已披露 Dropper 恶意包名（9 个）**：`com.qaz123789.serviceone`、`com.sbbqcfnvd.skgkkvba`、`com.securegroup.assistant`、`com.seplatmsm.skfplzbh`、`eugmx.xjrhry.eroreqxo`、`gqcvctl.msthh.swxgkyv`、`ouyudz.wqrecg.blxal`、`plnfexcq.fehlwuggm.kyxvb`、`xkeqoi.iochvm.vmyab`
  * **滥用系统权限与核心 API**：默认电话应用（Default Dialer）、无障碍服务（Android Accessibility Services API）、`MediaProjection` 屏幕录制投屏 API、前后摄像头实时视频流与拍照、录音、短信（SMS）读写、通讯录增删、地理位置及已安装应用列表读取、蓝牙与屏幕状态监听

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（低息贷款与银行客服钓鱼诱骗）

* **行为序列与强迫交互**：
  1. **早期与经典变体贷款诱饵**：自 2022 年 4 月起，威胁行为体面向韩国手机用户开展移动钓鱼（Mishing），仿冒逾 20 家韩国银行及金融机构，以「提供更低利率贷款优惠（loan offer with a lower interest rate）」为借口诱导用户接触涉诈渠道。
  2. **电话核实与侧载投递**：在早期版本中，恶意应用直接在仿冒金融 App 内引导受害者拨打所谓银行客服热线；而在 2024 年 11 月披露的新变体中，攻击者通过钓鱼渠道诱骗受害者下载伪装成助手或金融服务的 Android Dropper 安装包（如 `com.securegroup.assistant` 等包名）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **低息贷款诱饵**：早期 FakeCall 变体在仿冒不同金融机构的应用界面内，以提供更低利率的贷款优惠为名诱导受害者主动拨打银行电话（"prompt users to call the bank from within the malicious app imitating various financial institutions under the guise of a loan offer with a lower interest rate"）。

#### 阶段 2：诱导进入与下载/侧载（两阶段 Dropper 释放核心载荷）

* **行为序列与强迫交互**：
  1. **绕过常规应用商店拦截实施侧载**：受害者在引导下绕过官方应用商店限制，侧载安装一阶段 Dropper APK（涵盖 `com.qaz123789.serviceone`、`com.sbbqcfnvd.skgkkvba` 等 9 个已披露包名）。
  2. **静默部署二阶段语音钓鱼木马**：Dropper 安装运行后在后台释放并安装实际负责呼出劫持、无障碍控制与间谍窃密的二阶段核心载荷，同时监控设备蓝牙状态与屏幕亮灭状态以寻找最佳交互时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（诱导切换默认拨号器与无障碍自授权）

* **行为序列与强迫交互**：
  1. **诱导设为系统默认电话应用（Default Dialer）**：新变体在端内明确提示并指示用户将该恶意应用设置为系统默认拨号器（"instructs the user to set the app as the default dialer"），从而获取监听并操控设备所有呼入与呼出电话的系统级能力，规避第三方来电识别软件的骚扰/诈骗号码预警。
  2. **滥用无障碍服务自动批准高危权限**：一旦诱骗用户授予无障碍服务（Accessibility Services）权限，FakeCall 即可读取屏幕显示内容，并自动模拟点击系统授权弹窗为自身授予录音、短信、通讯录、定位、相机及 `MediaProjection` 屏幕捕获等额外权限，彻底架空用户后续知情同意。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **默认拨号器设置指令**：恶意应用在运行过程中明确要求并引导用户将其设为 Android 系统的默认电话应用（"instructs the user to set the app as the default dialer"），以便接管全部通话控制权。

#### 阶段 4：窃密、通话劫持与收割（去电篡改与高仿银行通话界面欺诈）

* **行为序列与强迫交互**：
  1. **主动拨打官方客服时的静默改号重定向**：当受害者因心存疑虑或业务需要，主动拨打其真实开户银行的官方客服电话进行核实时，已夺取默认拨号器身份的 FakeCall 立即拦截该去电请求，并将实际拨出的目标号码静默篡改为攻击者控制的诈骗号码（rogue number）。
  2. **伪造原生通话 UI 掩盖真实连线号码**：与此同时，木马在手机前台弹出高度逼真的伪造通话界面——复刻原生 Android 通话界面样式，并在屏幕上赫然显示**真实的银行官方电话号码**。受害者误以为自己正与银行官方客服通话，毫无防备地向骗子或预录的「银行职员」语音系统泄露账户登录凭据、银行卡号及敏感个人身份信息。
  3. **全维度终端监视与屏幕劫持**：除语音钓鱼外，FakeCall 还持续窃取短信（SMS）、联系人列表、地理定位与已安装应用清单，增删通讯录联系人以进一步配合伪装，调用前后摄像头拍摄照片及实时视频流、截取环境音频片段，并利用 `MediaProjection` API 对受害者设备上的全部操作进行视频级投屏监控，最终完成金融账户接管与资金盗转。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **伪造官方通话界面与假冒银行员工对话**：受害者拨打银行时，恶意应用渲染高仿 Android 原生通话界面展示银行真实官方电话号码，并由诈骗坐席或仿真语音模拟银行员工与受害者对话，诱导其透露登录凭据、信用卡号及银行账户详情（"engage in voice phishing by simulating conversations with bank employees" / "displaying a convincing fake UI that appears to be the legitimate Android's call interface showing the real bank's phone number"）。

---

### 真实样本静态逆向与代码对抗特征

* **Dropper 载荷包名特征（The Hacker News 汇总 Zimperium 披露）**：大量采用随机无意义字符组合包名以逃避人工识别，同时混杂具迷惑性的服务/安全助手命名（`com.qaz123789.serviceone`、`com.securegroup.assistant`、`com.sbbqcfnvd.skgkkvba`、`com.seplatmsm.skfplzbh`、`eugmx.xjrhry.eroreqxo`、`gqcvctl.msthh.swxgkyv`、`ouyudz.wqrecg.blxal`、`plnfexcq.fehlwuggm.kyxvb`、`xkeqoi.iochvm.vmyab`）。
* **核心权限与 API 滥用组合**：
  * **Default Dialer 劫持**：取代系统拨号器截获外呼意图并实时改写目的号码，同时覆盖原生通话屏幕渲染虚假主/被叫号码；
  * **Accessibility Service 滥用**：截获屏幕内容并对系统权限弹窗执行自动化自授权；
  * **MediaProjection API 与多媒体监控**：实现整机屏幕操作流式录制，并扩展支持蓝牙状态（Bluetooth status）与屏幕状态（device screen state）监控，联动前后双摄实时流、音频抓取与短信/通讯录全量窃取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New FakeCall Malware Variant Hijacks Android Devices for Fraudulent Banking Calls](https://thehackernews.com/2024/11/new-fakecall-malware-variant-hijacks.html)
  * [Check Point Security Report: FakeCalls Android Trojan Mimicking 20+ Financial Apps](https://dutchcloudcommunity.nl/wp-content/uploads/2024/08/Check-Point-Security-Report-2024.pdf)
