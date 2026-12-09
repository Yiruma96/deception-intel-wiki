# [事件] 印尼WhatsApp伪装结婚请柬APK诱导授短信权限窃取OTP

* **攻击类型**：即时通讯社会工程 APK 投递；高危短信权限诱导与移动银行 OTP 窃取
* **活跃时间与地区**：2023 年 1 月 29 日（印尼通信与数字部 Komdigi 发布辟谣通报）至 2025 年 8 月（印尼国家网络与密码局 BSSN 持续发布专项安全预警） · 印度尼西亚 · 原文未披露具体发案数与涉案金额
* **涉事软件与样本**：经 WhatsApp 投递的仿冒电子结婚请柬 Android 安装包（BSSN 官方预警聊天实拍图示例文件名为 `Surat Undangan Pernikahan Digital .apk`，体积 6.6 MB）；涉及读取短信/彩信、接收短信及发送短信三类敏感权限；原文未披露具体包名、签名证书、C2 域名或文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 投递伪装电子结婚请柬 APK 与反复催促点击

* **行为序列与强迫交互**：
  1. 诈骗分子通过陌生号码在 WhatsApp 中向目标用户发送后缀为 `.apk` 的文件或应用下载链接，伪装成电子结婚请柬（Undangan Pernikahan Elektronik / Digital）。
  2. 当收件人反问发件人身份或怀疑对方发错对象时，施害方并未正面报出姓名，而是反复以“打开才能看清详情、确认是不是亲友”等话术持续施压，诱导受害者点击文件。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 诱骗聊天原话（BSSN 官方预警通报实拍聊天截图）】**
> * 投递附件名：`"Surat Undangan Pernikahan Digital .apk"`（电子结婚请柬.apk）
> * `"Kami harap kehadiran nya"`（期待您的出席）
> * `"Silahkan di buka agar lebih jelas dan kenal kk"`（请打开看看，这样更清楚也方便认出是谁）
> * `"Silahkan di buka KK supaya lebih jelas dan tau saudara atau bukan"`（请打开查看，这样更清楚也能知道是不是亲友）
> * `"Silahkan di buka agar lebih jelas 🙏"`（请打开以便看得更清楚 🙏）
>
> **【原文转述话术（Komdigi 通报）】**
> * 诈骗者在 WhatsApp 消息中声称附带链接/文件为电子结婚请柬，要求收件人打开该应用以查看更详细的婚礼邀请信息。

![阶段 1 实景（报告原图）：印尼国家网络与密码局（BSSN）官方安全预警图示，左侧展示了诈骗分子通过 WhatsApp 发送伪装结婚请柬 APK 并连续催促目标打开查看的真实对话记录](../../../../assets/report_screenshots/p1_perm/www-bssn-go-id-de5c90e526_05943db5.png)

#### 阶段 2：诱导受害者脱离官方商店侧载安装可执行包

* **行为序列与强迫交互**：
  1. 受害者受熟人社交礼仪与好奇心驱使，将 `.apk` 安装包误认为普通电子文档或图片请柬，在 WhatsApp 对话框内直接点击下载并绕过官方应用商店完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：连续诱导授予三类高危短信访问权限

* **行为序列与强迫交互**：
  1. 恶意应用点击启动后，立即依次申请多项高危短信权限：首先是读取手机及 SIM 卡中已存短信/彩信的权限（`Baca SMS atau MMS`）。
  2. 随后继续申请接收短信权限（`Terima SMS`），以便在受害者不知情的情况下监控乃至静默删除新收到的短信。
  3. 同时申请发送短信权限（`Kirim SMS`），使恶意程序无需受害者确认即可代发短信（包含收费短信）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取网银 OTP 与历史短信凭证实施账户盗刷

* **行为序列与强迫交互**：
  1. 全部权限放行且应用驻留设备后，攻击者结合此前从数据泄露渠道获取的受害者移动银行用户名与密码发起登录，并借恶意应用实时截获短信下发的一次性动态验证码（OTP）。
  2. 攻击者还可翻查受害者未及时删除的短信银行历史记录（如 SMS-Banking PIN 码等敏感信息），据此完成对受害者银行账户资金的未经授权划转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Imbauan Keamanan Modus Penipuan Menggunakan Undangan Pernikahan Elektronik .APK - BSSN](https://www.bssn.go.id/imbauan-keamanan-modus-penipuan-menggunakan-undangan-pernikahan-elektronik-apk)
  * [[HOAKS] Aplikasi Undangan Pernikahan Digital - Komdigi](https://www.komdigi.go.id/berita/berita-hoaks/detail/hoaks-aplikasi-undangan-pernikahan-digital)
